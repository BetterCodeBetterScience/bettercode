"""
Simulation-Based Inference for Time Series Data

This module provides functionality for performing simulation-based inference (SBI)
on time series data using neural posterior estimation (NPE) with time-series embeddings.

Based on: https://sbi.readthedocs.io/en/latest/how_to_guide/20_time_series_embedding.html
"""

import os
import torch
import numpy as np
from torch import nn
from typing import Optional, Tuple, Dict, Any, Callable

from sbi.inference import NPE
from sbi.neural_nets import embedding_nets, posterior_nn
from sbi.utils import BoxUniform
from sbi.utils.sbiutils import within_support


# ============================================================================
# Device and Training Configuration Helpers
# ============================================================================


def get_default_device(
    device: torch.device | str | None = None,
) -> torch.device:
    """Resolve the compute device, auto-detecting CUDA, then MPS, then CPU.

    Normalizes accelerator devices to include an explicit index (e.g.,
    ``mps:0`` or ``cuda:0``) so tensor devices match the string passed to
    ``sbi`` trainers without device-mismatch warnings. Enables CPU fallback
    for unsupported Metal ops when MPS is selected.

    Args:
        device: Explicit device or ``None`` to auto-detect.

    Returns:
        Resolved ``torch.device``.
    """
    if device is None:
        if torch.cuda.is_available():
            resolved = torch.device(f'cuda:{torch.cuda.current_device()}')
        elif torch.backends.mps.is_available():
            resolved = torch.device('mps:0')
        else:
            resolved = torch.device('cpu')
    else:
        resolved = torch.device(device)
        if resolved.type == 'cuda' and resolved.index is None:
            index = torch.cuda.current_device() if torch.cuda.is_available() else 0
            resolved = torch.device(f'cuda:{index}')
        elif resolved.type == 'mps' and resolved.index is None:
            resolved = torch.device('mps:0')

    if resolved.type == 'mps':
        os.environ.setdefault('PYTORCH_ENABLE_MPS_FALLBACK', '1')

    return resolved


def choose_training_batch_size(
    n_simulations: int,
    device: torch.device | str,
) -> int:
    """Choose a training batch size suited to dataset size and device.

    Targets roughly 25+ gradient steps per epoch on the 90% training split
    while scaling up to larger power-of-two batches on GPU accelerators
    (CUDA/MPS) to amortize kernel-launch overhead.

    Args:
        n_simulations: Number of training simulations.
        device: Target compute device.

    Returns:
        Recommended positive batch size not exceeding ``n_simulations``.
    """
    if n_simulations <= 1:
        return 1

    resolved = torch.device(device)
    is_gpu = resolved.type in {'cuda', 'mps'}
    min_batch = 64
    max_batch = 512 if is_gpu else 128

    # Aim for at least ~25 updates per epoch on the ~90% training split
    target = int(0.9 * n_simulations) // 25
    clamped = max(min_batch, min(max_batch, target))
    # Snap to nearest power of two within [min_batch, max_batch]
    batch_size = 1 << int(round(np.log2(clamped)))
    batch_size = max(min_batch, min(max_batch, batch_size))
    return min(batch_size, n_simulations)


def choose_evaluation_batch_size(
    n_experiments: int,
    device: torch.device | str,
) -> int:
    """Choose the number of test observations to evaluate in parallel.

    Uses larger observation batches on GPU accelerators (CUDA/MPS) to saturate
    parallel cores during neural posterior sampling while keeping CPU memory
    usage modest.

    Args:
        n_experiments: Total number of test observations to evaluate.
        device: Target compute device.

    Returns:
        Positive evaluation batch size not exceeding ``n_experiments``.
    """
    if n_experiments <= 1:
        return 1

    resolved = torch.device(device)
    is_gpu = resolved.type in {'cuda', 'mps'}
    target_batch = 64 if is_gpu else 8
    return min(target_batch, n_experiments)


# ============================================================================
# Simulator Functions
# ============================================================================


def damped_oscillator_simulator(
    theta: torch.Tensor,
    t: Optional[torch.Tensor] = None,
    noise_std: float = 0.05,
) -> torch.Tensor:
    """
    Simulate a damped harmonic oscillator.

    Parameters:
    -----------
    theta : torch.Tensor, shape (batch_size, 3) or (3,)
        Parameters [omega_0, gamma, amplitude]
        - omega_0: natural frequency (0.5 to 3.0 rad/s)
        - gamma: damping coefficient (0.1 to 1.0)
        - amplitude: initial amplitude (0.5 to 2.0)
    t : torch.Tensor or None
        Time points. If None, use 100 points from 0 to 10.
    noise_std : float
        Standard deviation of Gaussian noise

    Returns:
    --------
    x : torch.Tensor, shape (batch_size, n_timesteps) or (n_timesteps,)
        Simulated time series
    """
    if t is None:
        t = torch.linspace(0, 10, 100, device=theta.device)
    else:
        t = t.to(theta.device)

    # Handle both single parameter set and batches
    if theta.ndim == 1:
        theta = theta.unsqueeze(0)

    omega_0 = theta[:, 0:1]  # shape (batch_size, 1)
    gamma = theta[:, 1:2]
    amplitude = theta[:, 2:3]

    # Damped frequency
    omega = torch.sqrt(torch.clamp(omega_0**2 - gamma**2, min=0.01))

    # Time series: A * exp(-gamma*t) * cos(omega*t)
    t = t.unsqueeze(0)  # shape (1, n_timesteps)
    x = amplitude * torch.exp(-gamma * t) * torch.cos(omega * t)

    # Add Gaussian noise
    noise = torch.randn_like(x) * noise_std
    x = x + noise

    return x.squeeze(0) if theta.shape[0] == 1 else x


def ricker_model(
    N: float, r: float, sigma: float = 0.3, phi: float = 10
) -> Tuple[float, float]:
    """
    Ricker model with stochasticity.
    Defaults from Wood, 2010, Nature

    Parameters:
    -----------
    N : float
        Current population size.
    r : float
        Intrinsic growth rate.
    sigma : float
        Growth rate variability (normally distributed).
    phi : float
        Measurement error term (Poisson distributed).

    Returns:
    --------
    N_next : float
        Next population size.
    y_next : float
        Observed population (with measurement error).
    """
    N_next = r * N * np.exp(-N + np.random.normal(0, sigma))
    y_next = np.random.poisson(N_next * phi)
    return N_next, y_next


def ricker_simulator(
    params: torch.Tensor,
    t: Optional[torch.Tensor] = None,
    n_time_steps: int = 250,
    starting_n: float = 1.0,
    device: Optional[torch.device] = None,
) -> torch.Tensor:
    """
    Simulate Ricker population dynamics model.

    Parameters:
    -----------
    params : torch.Tensor, shape (3,)
        Parameters [r, sigma, phi]
        - r: intrinsic growth rate
        - sigma: growth rate variability
        - phi: measurement error term
    t : torch.Tensor or None
        Time points (not used, for API compatibility).
    n_time_steps : int
        Number of time steps to simulate.
    starting_n : float
        Initial population size.
    device : torch.device or None
        Device to place output tensor on. If None, uses params.device.

    Returns:
    --------
    torch.Tensor, shape (n_time_steps,)
        Simulated time series of observed population
    """
    r = params[0].cpu().numpy()
    sigma = params[1].cpu().numpy()
    phi = params[2].cpu().numpy()

    N = starting_n
    timeseries = []
    for _ in range(n_time_steps):
        N, y = ricker_model(N, r, sigma, phi)
        timeseries.append(y)

    if device is None:
        device = params.device
    return torch.as_tensor(np.array(timeseries), dtype=torch.float32, device=device)


def ricker_simulator_batch(
    params: torch.Tensor | np.ndarray,
    n_time_steps: int = 250,
    starting_n: float = 1.0,
    device: torch.device | None = None,
) -> torch.Tensor:
    """Vectorized Ricker simulator for a batch of parameter sets.

    Args:
        params: Parameter array or tensor of shape ``(batch_size, 3)`` or ``(3,)``
            with columns ``[r, sigma, phi]``.
        n_time_steps: Number of time steps to simulate.
        starting_n: Initial population size.
        device: Device for the returned tensor. Defaults to ``params.device`` if
            ``params`` is a tensor, otherwise CPU.

    Returns:
        Simulated observed count trajectories of shape ``(batch_size, n_time_steps)``.
    """
    if isinstance(params, torch.Tensor):
        if device is None:
            device = params.device
        params_np = params.detach().cpu().numpy()
    else:
        params_np = np.asarray(params)

    params_np = np.atleast_2d(params_np).astype(np.float64, copy=False)
    r = params_np[:, 0]
    sigma = params_np[:, 1]
    phi = params_np[:, 2]

    batch_size = params_np.shape[0]
    n_state = np.full(batch_size, starting_n, dtype=np.float64)
    timeseries = np.empty((batch_size, n_time_steps), dtype=np.float32)

    for step in range(n_time_steps):
        n_state = r * n_state * np.exp(-n_state + np.random.normal(0.0, sigma))
        timeseries[:, step] = np.random.poisson(n_state * phi)

    tensor = torch.from_numpy(timeseries)
    return tensor.to(device) if device is not None else tensor


# ============================================================================
# Embedding Network Classes
# ============================================================================


class TransformerEmbedding(nn.Module):
    """Transformer-based embedding for time series with global attention."""

    def __init__(
        self,
        input_dim: int = 1,
        d_model: int = 64,
        nhead: int = 4,
        num_layers: int = 2,
        dim_feedforward: int = 128,
        output_dim: int = 20,
        dropout: float = 0.1,
    ):
        super().__init__()
        self.d_model = d_model

        # Input projection
        self.input_projection = nn.Linear(input_dim, d_model)

        # Positional encoding
        self.pos_encoder = PositionalEncoding(d_model, dropout)

        # Transformer encoder
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=nhead,
            dim_feedforward=dim_feedforward,
            dropout=dropout,
            batch_first=True,
        )
        self.transformer = nn.TransformerEncoder(
            encoder_layer, num_layers=num_layers
        )

        # Output projection
        self.fc = nn.Linear(d_model, output_dim)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x shape: (batch_size, sequence_length)
        # Reshape to (batch_size, sequence_length, 1) for transformer
        x = x.unsqueeze(-1)

        # Project to d_model dimensions
        x = self.input_projection(x) * np.sqrt(self.d_model)

        # Add positional encoding
        x = self.pos_encoder(x)

        # Transformer encoding
        x = self.transformer(x)

        # Global average pooling over sequence dimension
        x = x.mean(dim=1)  # shape: (batch_size, d_model)

        # Project to output dimension
        x = self.fc(x)  # shape: (batch_size, output_dim)

        return x


class PositionalEncoding(nn.Module):
    """Positional encoding for transformer."""

    def __init__(
        self, d_model: int, dropout: float = 0.1, max_len: int = 5000
    ):
        super().__init__()
        self.dropout = nn.Dropout(p=dropout)

        # Create positional encoding matrix
        position = torch.arange(max_len).unsqueeze(1)
        div_term = torch.exp(
            torch.arange(0, d_model, 2) * (-np.log(10000.0) / d_model)
        )
        pe = torch.zeros(1, max_len, d_model)
        pe[0, :, 0::2] = torch.sin(position * div_term)
        pe[0, :, 1::2] = torch.cos(position * div_term)
        self.register_buffer('pe', pe)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x shape: (batch_size, seq_len, d_model)
        x = x + self.pe[:, : x.size(1), :]
        return self.dropout(x)


# ============================================================================
# SBI Training and Inference
# ============================================================================


def generate_training_data(
    prior: BoxUniform,
    simulator: Callable,
    n_simulations: int,
    device: torch.device,
    verbose: bool = False,
) -> Tuple[torch.Tensor, torch.Tensor]:
    """
    Generate training data for SBI.

    Parameters:
    -----------
    prior : BoxUniform
        Prior distribution over parameters.
    simulator : Callable
        Simulator function that takes parameters and returns time series.
    n_simulations : int
        Number of simulations to generate.
    device : torch.device
        Device to use for computation.
    verbose : bool
        Whether to print progress information.

    Returns:
    --------
    thetas : torch.Tensor, shape (n_simulations, n_params)
        Simulated parameters.
    xs : torch.Tensor, shape (n_simulations, n_timesteps)
        Simulated time series.
    """
    if verbose:
        print(f'Generating {n_simulations} simulations for training...')
        print(f'Using device: {device}')

    thetas = prior.sample((n_simulations,))
    thetas_cpu = thetas.cpu()
    xs = torch.stack([simulator(theta) for theta in thetas_cpu]).to(device)
    thetas = thetas.to(device)

    if verbose:
        print(f'Training data shape: {xs.shape}')
        print(f'Parameters shape: {thetas.shape}')

    return thetas, xs


def build_embedding_network(
    embedding_type: str, sequence_length: int, device: torch.device, **kwargs
) -> nn.Module:
    """
    Build embedding network for time series.

    Parameters:
    -----------
    embedding_type : str
        Type of embedding: 'cnn' or 'transformer'.
    sequence_length : int
        Length of time series.
    device : torch.device
        Device to use for computation.
    **kwargs : dict
        Additional arguments for embedding network.

    Returns:
    --------
    embedding_net : nn.Module
        Embedding network.
    """
    if embedding_type.lower() == 'cnn':
        embedding_net = embedding_nets.CausalCNNEmbedding(
            input_shape=(sequence_length,),
            num_conv_layers=kwargs.get('num_conv_layers', 4),
            pool_kernel_size=kwargs.get('pool_kernel_size', 8),
            output_dim=kwargs.get('output_dim', 20),
        ).to(device)
    elif embedding_type.lower() == 'transformer':
        embedding_net = TransformerEmbedding(
            input_dim=kwargs.get('input_dim', 1),
            d_model=kwargs.get('d_model', 64),
            nhead=kwargs.get('nhead', 4),
            num_layers=kwargs.get('num_layers', 2),
            dim_feedforward=kwargs.get('dim_feedforward', 128),
            output_dim=kwargs.get('output_dim', 20),
            dropout=kwargs.get('dropout', 0.1),
        ).to(device)
    else:
        raise ValueError(f'Unknown embedding type: {embedding_type}')

    return embedding_net


def train_npe(
    prior: BoxUniform,
    thetas: torch.Tensor,
    xs: torch.Tensor,
    embedding_net: nn.Module,
    device: torch.device | str,
    training_batch_size: Optional[int] = None,
    max_num_epochs: int = 100,
    verbose: bool = False,
) -> Tuple[Any, Any]:
    """
    Train Neural Posterior Estimator.

    Parameters:
    -----------
    prior : BoxUniform
        Prior distribution over parameters.
    thetas : torch.Tensor
        Simulated parameters.
    xs : torch.Tensor
        Simulated time series.
    embedding_net : nn.Module
        Embedding network.
    device : torch.device or str
        Device to use for computation.
    training_batch_size : int or None
        Batch size for training. If None, chosen automatically based on
        dataset size and device.
    max_num_epochs : int
        Maximum number of training epochs.
    verbose : bool
        Whether to print progress information.

    Returns:
    --------
    inference : NPE
        Trained inference object.
    posterior : NFlowsFlow
        Trained posterior distribution.
    """
    resolved_device = get_default_device(device)
    if training_batch_size is None:
        training_batch_size = choose_training_batch_size(
            len(thetas), resolved_device
        )

    # sbi builds the density estimator closure on CPU and moves it to `device`
    embedding_net = embedding_net.to('cpu')

    # Build density estimator
    density_estimator = posterior_nn(
        model='maf',
        embedding_net=embedding_net,
        z_score_theta='none',
        z_score_x='none',
    )

    # Create NPE inference object
    inference = NPE(
        prior=prior,
        density_estimator=density_estimator,
        device=str(resolved_device),
    )

    if verbose:
        print('Training neural posterior estimator...')
        print(f'Training on device: {resolved_device}')
        print(f'Training batch size: {training_batch_size}')

    # Ensure tensors match the target device, then add simulations and train
    thetas = thetas.to(resolved_device)
    xs = xs.to(resolved_device)
    inference = inference.append_simulations(thetas, xs)
    posterior = inference.train(
        training_batch_size=training_batch_size, max_num_epochs=max_num_epochs
    )

    if verbose:
        print('Training complete!')

    return inference, posterior


def sample_posterior(
    inference: Any,
    posterior: Any,
    x_obs: torch.Tensor,
    n_samples: int = 5000,
    verbose: bool = False,
    show_progress_bars: bool | None = None,
) -> torch.Tensor:
    """Sample from the posterior distribution for a single observation.

    Args:
        inference: Trained NPE inference object.
        posterior: Trained posterior density estimator.
        x_obs: Observed time series.
        n_samples: Number of samples to draw.
        verbose: Whether to print progress information.
        show_progress_bars: Whether to show sbi's sampling progress bar.
            Defaults to ``verbose``.

    Returns:
        Posterior samples of shape ``(n_samples, n_params)``.
    """
    if verbose:
        print(f'Drawing {n_samples} samples from posterior...')

    if show_progress_bars is None:
        show_progress_bars = verbose

    # Build the posterior conditioned on the observation
    posterior_conditioned = inference.build_posterior(posterior)
    posterior_samples = posterior_conditioned.sample(
        (n_samples,), x=x_obs, show_progress_bars=show_progress_bars
    )

    if verbose:
        print(f'Posterior samples shape: {posterior_samples.shape}')

    return posterior_samples


def _extract_box_support_bounds(
    prior: Any,
) -> tuple[np.ndarray, np.ndarray] | None:
    """Return CPU numpy ``(low, high)`` bounds if ``prior`` has box support."""
    support = getattr(prior, 'support', None)
    constraint = getattr(support, 'base_constraint', support)
    lower = getattr(constraint, 'lower_bound', None)
    upper = getattr(constraint, 'upper_bound', None)
    if isinstance(lower, torch.Tensor) and isinstance(upper, torch.Tensor):
        return lower.detach().cpu().numpy(), upper.detach().cpu().numpy()
    return None


@torch.no_grad()
def sample_posterior_batched(
    posterior_conditioned: Any,
    x_obs_batch: torch.Tensor,
    n_samples: int = 5000,
    max_total_samples: int = 320_000,
    max_rounds: int = 1000,
) -> torch.Tensor:
    """Draw posterior samples for a batch of observations using active-set rejection.

    Runs the neural density estimator on large GPU batches while dropping
    observations as soon as they accumulate ``n_samples`` accepted draws.
    Support filtering is performed in NumPy when box bounds are available to
    avoid per-observation MPS ``nonzero`` CPU fallbacks.

    Args:
        posterior_conditioned: Built sbi posterior (e.g., ``DirectPosterior``).
        x_obs_batch: Batch of observations with shape ``(batch_size, *event_shape)``.
        n_samples: Number of accepted posterior samples required per observation.
        max_total_samples: Maximum total candidate samples ``active_obs * draw_per_obs``
            generated in a single forward pass.
        max_rounds: Maximum rejection-sampling rounds before raising an error.

    Returns:
        CPU float32 tensor of shape ``(n_samples, batch_size, n_params)``.
    """
    if x_obs_batch.ndim == 1:
        x_obs_batch = x_obs_batch.unsqueeze(0)

    estimator = getattr(posterior_conditioned, 'posterior_estimator', None)
    prior = getattr(posterior_conditioned, 'prior', None)
    if estimator is None or prior is None:
        samples = posterior_conditioned.sample_batched(
            (n_samples,),
            x=x_obs_batch,
            show_progress_bars=False,
        )
        return samples.detach().cpu()

    estimator.eval()
    batch_size = x_obs_batch.shape[0]
    param_dim = prior.event_shape[0] if len(prior.event_shape) > 0 else 3
    box_bounds = _extract_box_support_bounds(prior)

    accepted_out = np.empty((n_samples, batch_size, param_dim), dtype=np.float32)
    accepted_counts = [0] * batch_size
    proposed_counts = [0] * batch_size
    active = list(range(batch_size))

    for _ in range(max_rounds):
        if not active:
            break

        num_active = len(active)
        per_obs_cap = max(1, max_total_samples // num_active)
        if proposed_counts[active[0]] == 0:
            # Slightly oversample on pass 1 so high-acceptance obs finish in one shot
            draw_per_obs = max(1, min(int(n_samples * 1.15) + 64, per_obs_cap))
        else:
            needed_draws = [
                int(
                    1.25
                    * (n_samples - accepted_counts[idx])
                    / max(accepted_counts[idx] / max(proposed_counts[idx], 1), 1e-3)
                )
                + 64
                for idx in active
            ]
            draw_per_obs = max(1, min(max(128, max(needed_draws)), per_obs_cap))

        x_active = x_obs_batch[active]
        candidates = estimator.sample(
            torch.Size((draw_per_obs,)), condition=x_active
        )
        candidates = candidates.reshape(draw_per_obs, num_active, param_dim)

        if box_bounds is not None:
            low_np, high_np = box_bounds
            cand_np = candidates.detach().cpu().numpy()
            mask_np = np.all((cand_np >= low_np) & (cand_np <= high_np), axis=-1)
        else:
            mask_np = (
                within_support(prior, candidates)
                .reshape(draw_per_obs, num_active)
                .detach()
                .cpu()
                .numpy()
            )
            cand_np = candidates.detach().cpu().numpy()

        next_active: list[int] = []
        for local_idx, orig_idx in enumerate(active):
            proposed_counts[orig_idx] += draw_per_obs
            acc = cand_np[mask_np[:, local_idx], local_idx]
            n_acc = acc.shape[0]
            if n_acc > 0:
                cur = accepted_counts[orig_idx]
                take = min(n_acc, n_samples - cur)
                accepted_out[cur : cur + take, orig_idx] = acc[:take]
                accepted_counts[orig_idx] = cur + take
            if accepted_counts[orig_idx] < n_samples:
                next_active.append(orig_idx)
        active = next_active

    if active:
        raise RuntimeError(
            f'Rejection sampling did not reach {n_samples} accepted samples '
            f'within {max_rounds} rounds for {len(active)} observation(s).'
        )

    return torch.from_numpy(accepted_out)


def compute_credible_intervals(
    samples: torch.Tensor,
    true_params: torch.Tensor,
    param_names: list,
    percentiles: list = [5, 25, 50, 75, 95],
    verbose: bool = False,
) -> Dict[str, Dict[str, float]]:
    """
    Compute credible intervals for posterior samples.

    Parameters:
    -----------
    samples : torch.Tensor, shape (n_samples, n_params)
        Posterior samples.
    true_params : torch.Tensor, shape (n_params,)
        True parameter values.
    param_names : list
        Names of parameters.
    percentiles : list
        Percentiles to compute.
    verbose : bool
        Whether to print results.

    Returns:
    --------
    results : dict
        Dictionary containing credible intervals and statistics.
    """
    samples_np = samples.cpu().numpy()
    results = {}

    if verbose:
        print('\nPosterior Credible Intervals:')
        print('=' * 70)

    for i, name in enumerate(param_names):
        quantiles = np.percentile(samples_np[:, i], percentiles)
        true_val = true_params[i].item()

        # Check if true value is in 90% credible interval
        in_ci = quantiles[0] <= true_val <= quantiles[4]

        results[name] = {
            'true_value': true_val,
            'median': quantiles[2],
            'mean': samples_np[:, i].mean(),
            'std': samples_np[:, i].std(),
            'ci_50': (quantiles[1], quantiles[3]),
            'ci_90': (quantiles[0], quantiles[4]),
            'in_90_ci': in_ci,
        }

        if verbose:
            print(f'\n{name}:')
            print(f'  True value: {true_val:.3f}')
            print(f'  Posterior median: {quantiles[2]:.3f}')
            print(
                f'  Posterior mean: {samples_np[:, i].mean():.3f} ± {samples_np[:, i].std():.3f}'
            )
            print(f'  50% CI: [{quantiles[1]:.3f}, {quantiles[3]:.3f}]')
            print(f'  90% CI: [{quantiles[0]:.3f}, {quantiles[4]:.3f}]')
            print(f"  True value in 90% CI: {'✓' if in_ci else '✗'}")

    # Calculate mean absolute error
    mae = np.abs(samples_np.mean(axis=0) - true_params.cpu().numpy()).mean()
    results['mae'] = mae

    if verbose:
        print(f"\n{'='*70}")
        print(f'Mean Absolute Error (MAE): {mae:.4f}')
        print(f"{'='*70}")

    return results


# ============================================================================
# Main Wrapper Function
# ============================================================================


def run_sbi_timeseries(
    simulator: Callable,
    prior_bounds: Tuple[torch.Tensor, torch.Tensor],
    true_params: torch.Tensor,
    n_simulations: int = 2000,
    n_posterior_samples: int = 5000,
    embedding_type: str = 'cnn',
    sequence_length: int = 250,
    training_batch_size: Optional[int] = None,
    max_num_epochs: int = 100,
    param_names: Optional[list] = None,
    device: Optional[torch.device | str] = None,
    random_seed: int = 42,
    verbose: bool = False,
    x_transform: Optional[Callable[[torch.Tensor], torch.Tensor]] = None,
    **embedding_kwargs,
) -> Dict[str, Any]:
    """
    Run complete SBI pipeline for time series data.

    Parameters:
    -----------
    simulator : Callable
        Simulator function that takes parameters and returns time series.
    prior_bounds : Tuple[torch.Tensor, torch.Tensor]
        Tuple of (low, high) bounds for uniform prior.
    true_params : torch.Tensor
        True parameter values for generating observation.
    n_simulations : int
        Number of training simulations.
    n_posterior_samples : int
        Number of posterior samples to draw.
    embedding_type : str
        Type of embedding: 'cnn' or 'transformer'.
    sequence_length : int
        Length of time series.
    training_batch_size : int or None
        Batch size for training. If None, chosen automatically based on
        dataset size and device.
    max_num_epochs : int
        Maximum number of training epochs.
    param_names : list or None
        Names of parameters. If None, uses ['param_0', 'param_1', ...].
    device : torch.device, str, or None
        Device to use. If None, auto-selects CUDA, MPS, or CPU.
    random_seed : int
        Random seed for reproducibility.
    verbose : bool
        Whether to print progress information.
    **embedding_kwargs : dict
        Additional arguments for embedding network.

    Returns:
    --------
    results : dict
        Dictionary containing:
        - 'posterior_samples': Posterior samples
        - 'x_obs': Observed time series
        - 'thetas': Training parameters
        - 'xs': Training time series
        - 'inference': Trained inference object
        - 'posterior': Trained posterior
        - 'credible_intervals': Credible interval statistics
        - 'device': Device used
    """
    # Set random seed
    torch.manual_seed(random_seed)
    np.random.seed(random_seed)

    # Set device
    device = get_default_device(device)

    if verbose:
        print(f'Using device: {device}')

    # Set parameter names
    if param_names is None:
        param_names = [f'param_{i}' for i in range(len(true_params))]

    # Define prior
    prior_low, prior_high = prior_bounds
    prior = BoxUniform(
        low=prior_low.to(device=device, dtype=torch.float32),
        high=prior_high.to(device=device, dtype=torch.float32),
        device=str(device),
    )

    # Generate training data
    thetas, xs = generate_training_data(
        prior=prior,
        simulator=simulator,
        n_simulations=n_simulations,
        device=device,
        verbose=verbose,
    )

    # Generate observed data
    x_obs = simulator(true_params).to(device)
    if verbose:
        print(
            f'\nTrue parameters: {dict(zip(param_names, true_params.tolist()))}'
        )
        print(f'Observation shape: {x_obs.shape}')

    # Apply optional input transform before embedding/inference
    xs_model = x_transform(xs) if x_transform is not None else xs
    x_obs_model = x_transform(x_obs) if x_transform is not None else x_obs

    # Build embedding network
    embedding_net = build_embedding_network(
        embedding_type=embedding_type,
        sequence_length=sequence_length,
        device=device,
        **embedding_kwargs,
    )

    # Train NPE
    inference, posterior = train_npe(
        prior=prior,
        thetas=thetas,
        xs=xs_model,
        embedding_net=embedding_net,
        device=device,
        training_batch_size=training_batch_size,
        max_num_epochs=max_num_epochs,
        verbose=verbose,
    )

    # Sample from posterior
    posterior_samples = sample_posterior(
        inference=inference,
        posterior=posterior,
        x_obs=x_obs_model,
        n_samples=n_posterior_samples,
        verbose=verbose,
    )

    # Compute credible intervals
    credible_intervals = compute_credible_intervals(
        samples=posterior_samples,
        true_params=true_params,
        param_names=param_names,
        verbose=verbose,
    )

    # Return results
    results = {
        'posterior_samples': posterior_samples,
        'x_obs': x_obs,
        'thetas': thetas,
        'xs': xs,
        'inference': inference,
        'posterior': posterior,
        'credible_intervals': credible_intervals,
        'device': device,
        'true_params': true_params,
        'param_names': param_names,
    }

    return results


# ============================================================================
# Convenience Functions for Common Simulators
# ============================================================================


def run_ricker_sbi(
    true_params: Optional[torch.Tensor] = None,
    n_simulations: int = 2000,
    n_posterior_samples: int = 5000,
    embedding_type: str = 'cnn',
    n_time_steps: int = 250,
    starting_n: float = 1.0,
    device: Optional[torch.device] = None,
    verbose: bool = False,
    **kwargs,
) -> Dict[str, Any]:
    """
    Run SBI for Ricker population model.

    Parameters:
    -----------
    true_params : torch.Tensor or None
        True parameters [r, sigma, phi]. If None, uses [44, 0.3, 10].
    n_simulations : int
        Number of training simulations.
    n_posterior_samples : int
        Number of posterior samples.
    embedding_type : str
        'cnn' or 'transformer'.
    n_time_steps : int
        Number of time steps to simulate.
    starting_n : float
        Initial population size.
    device : torch.device or None
        Device to use.
    verbose : bool
        Print progress information.
    **kwargs : dict
        Additional arguments for run_sbi_timeseries.

    Returns:
    --------
    results : dict
        Results from SBI pipeline.
    """
    if true_params is None:
        true_params = torch.tensor([44.0, 0.3, 10.0])

    # Create simulator wrapper with fixed parameters
    def simulator(params):
        return ricker_simulator(
            params, n_time_steps=n_time_steps, starting_n=starting_n
        )

    # Define prior bounds
    prior_bounds = (
        torch.tensor([1.0, 0.05, 1.0]),
        torch.tensor([100.0, 1.0, 50.0]),
    )

    param_names = [
        'r (growth rate)',
        'sigma (growth noise)',
        'phi (sampling noise)',
    ]

    kwargs.setdefault('x_transform', torch.log1p)

    return run_sbi_timeseries(
        simulator=simulator,
        prior_bounds=prior_bounds,
        true_params=true_params,
        n_simulations=n_simulations,
        n_posterior_samples=n_posterior_samples,
        embedding_type=embedding_type,
        sequence_length=n_time_steps,
        param_names=param_names,
        device=device,
        verbose=verbose,
        **kwargs,
    )


def run_damped_oscillator_sbi(
    true_params: Optional[torch.Tensor] = None,
    n_simulations: int = 2000,
    n_posterior_samples: int = 5000,
    embedding_type: str = 'cnn',
    n_time_steps: int = 100,
    device: Optional[torch.device] = None,
    verbose: bool = True,
    **kwargs,
) -> Dict[str, Any]:
    """
    Run SBI for damped harmonic oscillator.

    Parameters:
    -----------
    true_params : torch.Tensor or None
        True parameters [omega_0, gamma, amplitude]. If None, uses [1.8, 0.4, 1.3].
    n_simulations : int
        Number of training simulations.
    n_posterior_samples : int
        Number of posterior samples.
    embedding_type : str
        'cnn' or 'transformer'.
    n_time_steps : int
        Number of time steps to simulate.
    device : torch.device or None
        Device to use.
    verbose : bool
        Print progress information.
    **kwargs : dict
        Additional arguments for run_sbi_timeseries.

    Returns:
    --------
    results : dict
        Results from SBI pipeline.
    """
    if true_params is None:
        true_params = torch.tensor([1.8, 0.4, 1.3])

    # Create simulator wrapper
    def simulator(params):
        t = torch.linspace(0, 10, n_time_steps)
        return damped_oscillator_simulator(params, t=t)

    # Define prior bounds
    prior_bounds = (
        torch.tensor([0.5, 0.1, 0.5]),
        torch.tensor([3.0, 1.0, 2.0]),
    )

    param_names = ['ω₀ (frequency)', 'γ (damping)', 'A (amplitude)']

    return run_sbi_timeseries(
        simulator=simulator,
        prior_bounds=prior_bounds,
        true_params=true_params,
        n_simulations=n_simulations,
        n_posterior_samples=n_posterior_samples,
        embedding_type=embedding_type,
        sequence_length=n_time_steps,
        param_names=param_names,
        device=device,
        verbose=verbose,
        **kwargs,
    )


# ============================================================================
# Example Usage
# ============================================================================

if __name__ == '__main__':
    # Example: Run SBI for Ricker model
    print('Running SBI for Ricker population model...')
    print('=' * 70)

    results = run_ricker_sbi(
        true_params=torch.tensor([44.0, 0.3, 10.0]),
        n_simulations=2000,
        n_posterior_samples=5000,
        embedding_type='cnn',
        n_time_steps=250,
        max_num_epochs=100,
        verbose=False,
    )

    print('\n' + '=' * 70)
    print('SBI complete! Results summary:')
    print(f"  - Posterior samples shape: {results['posterior_samples'].shape}")
    print(f"  - MAE: {results['credible_intervals']['mae']:.4f}")
    print('=' * 70)
