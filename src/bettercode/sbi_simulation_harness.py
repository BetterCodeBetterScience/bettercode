"""
Simulation Harness for SBI Parameter Recovery Experiments

This module provides functionality to run multiple SBI experiments with randomly
generated parameters to evaluate parameter recovery performance.
"""

import torch
import numpy as np
import pandas as pd
from pathlib import Path
from typing import Optional, Dict, List, Tuple
from datetime import datetime
import hashlib
import json
import os
from dotenv import load_dotenv
import pickle
from sbi.utils import BoxUniform

# Support both relative import (when used as module) and direct execution
try:
    from .sbi_timeseries import (
        ricker_simulator,
        ricker_simulator_batch,
        generate_training_data,
        build_embedding_network,
        train_npe,
        sample_posterior,
        sample_posterior_batched,
        compute_credible_intervals,
        get_default_device,
        choose_training_batch_size,
        choose_evaluation_batch_size,
    )
except ImportError:
    from sbi_timeseries import (
        ricker_simulator,
        ricker_simulator_batch,
        generate_training_data,
        build_embedding_network,
        train_npe,
        sample_posterior,
        sample_posterior_batched,
        compute_credible_intervals,
        get_default_device,
        choose_training_batch_size,
        choose_evaluation_batch_size,
    )

# Load environment variables from .env file
load_dotenv()


class SBISimulationHarness:
    """
    Harness for running multiple SBI simulations with random parameter sets.
    """

    def __init__(
        self,
        output_dir: Optional[str] = None,
        models_dir: Optional[str] = None,
        device: Optional[torch.device | str] = None,
        random_seed: Optional[int] = None,
    ):
        """
        Initialize simulation harness.

        Parameters:
        -----------
        output_dir : str or None
            Directory to save results. If None, creates 'sbi_simulations' in current directory.
        models_dir : str or None
            Directory to save trained models. If None, checks MODELS_DIR environment variable,
            then falls back to 'trained_models' subdirectory in output_dir.
        device : torch.device, str, or None
            Device to use. If None, auto-selects CUDA, MPS, or CPU.
        random_seed : int or None
            Random seed for reproducibility. If None, no seed is set.
        """
        self.output_dir = Path(output_dir) if output_dir else Path("sbi_simulations")
        self.output_dir.mkdir(exist_ok=True, parents=True)

        # Determine models directory from: explicit arg > env var > output_dir/trained_models
        if models_dir:
            self.models_dir = Path(models_dir)
        elif os.getenv("MODELS_DIR"):
            self.models_dir = Path(os.getenv("MODELS_DIR"))
        else:
            self.models_dir = self.output_dir / "trained_models"

        self.models_dir.mkdir(exist_ok=True, parents=True)

        self.device = get_default_device(device)

        if random_seed is not None:
            torch.manual_seed(random_seed)
            np.random.seed(random_seed)

        self.results = []
        self.trained_posterior = None
        self.model_metadata = None

        print("Simulation harness initialized")
        print(f"  Output directory: {self.output_dir}")
        print(f"  Models directory: {self.models_dir}")
        print(f"  Device: {self.device}")

    def generate_random_ricker_params(
        self,
        r_range: Tuple[float, float] = (1.0, 100.0),
        sigma_range: Tuple[float, float] = (0.05, 1.0),
        phi_range: Tuple[float, float] = (1.0, 50.0),
    ) -> torch.Tensor:
        """
        Generate random parameters for Ricker model.

        Parameters:
        -----------
        r_range : Tuple[float, float]
            Range for intrinsic growth rate.
        sigma_range : Tuple[float, float]
            Range for growth rate variability.
        phi_range : Tuple[float, float]
            Range for measurement error term.

        Returns:
        --------
        params : torch.Tensor, shape (3,)
            Random parameters [r, sigma, phi].
        """
        r = np.random.uniform(*r_range)
        sigma = np.random.uniform(*sigma_range)
        phi = np.random.uniform(*phi_range)

        return torch.tensor([r, sigma, phi], dtype=torch.float32)

    def generate_random_oscillator_params(
        self,
        omega_0_range: Tuple[float, float] = (0.5, 3.0),
        gamma_range: Tuple[float, float] = (0.1, 1.0),
        amplitude_range: Tuple[float, float] = (0.5, 2.0),
    ) -> torch.Tensor:
        """
        Generate random parameters for damped oscillator.

        Parameters:
        -----------
        omega_0_range : Tuple[float, float]
            Range for natural frequency.
        gamma_range : Tuple[float, float]
            Range for damping coefficient.
        amplitude_range : Tuple[float, float]
            Range for initial amplitude.

        Returns:
        --------
        params : torch.Tensor, shape (3,)
            Random parameters [omega_0, gamma, amplitude].
        """
        omega_0 = np.random.uniform(*omega_0_range)
        gamma = np.random.uniform(*gamma_range)
        amplitude = np.random.uniform(*amplitude_range)

        return torch.tensor([omega_0, gamma, amplitude], dtype=torch.float32)

    def _get_model_filepath(
        self,
        embedding_type: str,
        n_simulations: int,
        n_time_steps: int,
        prior_bounds: List,
    ) -> Path:
        """Generate consistent filepath for saved model."""
        model_name = (
            f"ricker_npe_{embedding_type}_{n_simulations}sims_{n_time_steps}steps.pkl"
        )
        return self.models_dir / model_name

    def _get_training_data_filepath(
        self,
        n_simulations: int,
        n_time_steps: int,
        prior_bounds: List[Tuple[float, float]],
    ) -> Path:
        """Generate consistent filepath for cached training simulations."""
        canonical_bounds = [(float(lo), float(hi)) for lo, hi in prior_bounds]
        bounds_hash = hashlib.sha256(
            json.dumps(canonical_bounds).encode("utf-8")
        ).hexdigest()[:8]
        filename = (
            f"ricker_training_data_{n_simulations}sims_"
            f"{n_time_steps}steps_{bounds_hash}.pt"
        )
        return self.models_dir / filename

    def save_training_data(
        self,
        theta: torch.Tensor,
        x: torch.Tensor,
        prior_bounds: List[Tuple[float, float]],
        n_simulations: int,
        n_time_steps: int,
    ) -> Path:
        """Save generated training simulations to disk on CPU for reuse."""
        filepath = self._get_training_data_filepath(
            n_simulations, n_time_steps, prior_bounds
        )
        canonical_bounds = [(float(lo), float(hi)) for lo, hi in prior_bounds]
        payload = {
            "theta": theta.detach().cpu(),
            "x": x.detach().cpu(),
            "prior_bounds": canonical_bounds,
            "n_simulations": n_simulations,
            "n_time_steps": n_time_steps,
            "simulator": "ricker",
            "timestamp": datetime.now().isoformat(),
        }
        tmp_filepath = filepath.with_suffix(".pt.tmp")
        torch.save(payload, tmp_filepath)
        tmp_filepath.replace(filepath)
        print(f"Training simulations saved to: {filepath}")
        return filepath

    def load_training_data(
        self,
        n_simulations: int,
        n_time_steps: int,
        prior_bounds: List[Tuple[float, float]],
    ) -> Optional[Tuple[torch.Tensor, torch.Tensor]]:
        """Load cached training simulations if they exist and match configuration."""
        filepath = self._get_training_data_filepath(
            n_simulations, n_time_steps, prior_bounds
        )
        if not filepath.exists():
            return None

        print(f"Loading cached training simulations from: {filepath}")
        data = torch.load(filepath, map_location=self.device, weights_only=True)
        canonical_bounds = [(float(lo), float(hi)) for lo, hi in prior_bounds]
        theta = data.get("theta")
        x = data.get("x")

        if (
            data.get("prior_bounds") != canonical_bounds
            or data.get("n_simulations") != n_simulations
            or data.get("n_time_steps") != n_time_steps
            or data.get("simulator") != "ricker"
            or not isinstance(theta, torch.Tensor)
            or not isinstance(x, torch.Tensor)
            or theta.shape != (n_simulations, len(canonical_bounds))
            or x.shape != (n_simulations, n_time_steps)
        ):
            print(
                "  Cached training simulations do not match configuration; regenerating."
            )
            return None

        return theta.to(self.device), x.to(self.device)

    def generate_or_load_training_data(
        self,
        prior: BoxUniform,
        prior_bounds: List[Tuple[float, float]],
        n_simulations: int,
        n_time_steps: int = 250,
        force_resimulate: bool = False,
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        """Load cached training simulations or generate and cache new ones."""
        if not force_resimulate:
            cached = self.load_training_data(n_simulations, n_time_steps, prior_bounds)
            if cached is not None:
                return cached

        simulator = (
            ricker_simulator
            if n_time_steps == 250
            else lambda params: ricker_simulator(params, n_time_steps=n_time_steps)
        )
        theta, x = generate_training_data(prior, simulator, n_simulations, self.device)
        if theta.shape == (n_simulations, len(prior_bounds)) and x.shape == (
            n_simulations,
            n_time_steps,
        ):
            self.save_training_data(theta, x, prior_bounds, n_simulations, n_time_steps)
        return theta, x

    def save_trained_model(
        self,
        posterior,
        inference,
        embedding_net,
        prior_bounds,
        embedding_type,
        n_simulations,
        n_time_steps,
        max_num_epochs,
        training_batch_size: Optional[int] = None,
    ):
        """Save trained posterior and associated objects."""
        filepath = self._get_model_filepath(
            embedding_type, n_simulations, n_time_steps, prior_bounds
        )

        model_data = {
            "posterior": posterior,
            "inference": inference,
            "embedding_net": embedding_net,
            "prior_bounds": prior_bounds,
            "x_transform": "log1p",
            "embedding_type": embedding_type,
            "n_simulations": n_simulations,
            "n_time_steps": n_time_steps,
            "max_num_epochs": max_num_epochs,
            "training_batch_size": training_batch_size,
            "device": str(self.device),
            "timestamp": datetime.now().isoformat(),
        }

        torch.save(model_data, filepath)

        print(f"Trained model saved to: {filepath}")
        return filepath

    def load_trained_model(
        self,
        embedding_type: str,
        n_simulations: int,
        n_time_steps: int,
        prior_bounds: List,
    ):
        """Load previously trained posterior if it exists."""
        filepath = self._get_model_filepath(
            embedding_type, n_simulations, n_time_steps, prior_bounds
        )

        if not filepath.exists():
            return None

        print(f"Loading trained model from: {filepath}")
        try:
            model_data = torch.load(
                filepath, map_location=self.device, weights_only=False
            )
        except RuntimeError:
            # Support legacy checkpoints saved with raw pickle.dump
            with open(filepath, "rb") as f:
                model_data = pickle.load(f)

        if (
            model_data.get("prior_bounds") != prior_bounds
            or model_data.get("x_transform") != "log1p"
        ):
            print(
                f"  Saved model metadata (prior_bounds={model_data.get('prior_bounds')}, "
                f"x_transform={model_data.get('x_transform')}) "
                f"does not match requested configuration; retraining."
            )
            return None

        # Move models to target device
        embedding_net = model_data.get("embedding_net")
        if hasattr(embedding_net, "to"):
            embedding_net.to(self.device)

        posterior = model_data.get("posterior")
        if hasattr(posterior, "to"):
            posterior.to(self.device)
        if hasattr(posterior, "_neural_net"):
            posterior._neural_net.to(self.device)

        inference = model_data.get("inference")
        if hasattr(inference, "_neural_net") and inference._neural_net is not None:
            inference._neural_net.to(self.device)
        if hasattr(inference, "_device"):
            inference._device = str(self.device)

        print(f"  Model trained on {model_data['n_simulations']} simulations")
        print(f"  Embedding type: {model_data['embedding_type']}")
        print(f"  Original training date: {model_data['timestamp']}")
        print(f"  Moved model to device: {self.device}")

        return model_data

    def train_or_load_posterior(
        self,
        prior_bounds: List[Tuple[float, float]],
        n_simulations: int = 2000,
        embedding_type: str = "cnn",
        n_time_steps: int = 250,
        max_num_epochs: int = 100,
        training_batch_size: Optional[int] = None,
        force_retrain: bool = False,
        force_resimulate: bool = False,
        verbose: bool = True,
    ):
        """Train a new posterior or load existing one.

        Parameters:
        -----------
        prior_bounds : List[Tuple[float, float]]
            Prior bounds for [r, sigma, phi].
        n_simulations : int
            Number of training simulations.
        embedding_type : str
            'cnn' or 'transformer'.
        n_time_steps : int
            Number of time steps.
        max_num_epochs : int
            Maximum training epochs.
        training_batch_size : int or None
            Batch size for training. If None, chosen automatically based on
            dataset size and device.
        force_retrain : bool
            If True, retrain even if saved model exists.
        force_resimulate : bool
            If True, regenerate training simulations even if cached data exists.
        verbose : bool
            Print progress.

        Returns:
        --------
        model_data : dict
            Dictionary with posterior, inference, and embedding_net.
        """
        # Try to load existing model
        if not force_retrain:
            model_data = self.load_trained_model(
                embedding_type, n_simulations, n_time_steps, prior_bounds
            )
            if model_data is not None:
                self.trained_posterior = model_data["posterior"]
                self.model_metadata = model_data
                return model_data

        batch_size = (
            training_batch_size
            if training_batch_size is not None
            else choose_training_batch_size(n_simulations, self.device)
        )

        # Train new model
        if verbose:
            print("\nTraining new posterior...")
            print(f"  Prior bounds: {prior_bounds}")
            print(f"  Training simulations: {n_simulations}")
            print(f"  Embedding type: {embedding_type}")
            print(f"  Training batch size: {batch_size}")

        prior = BoxUniform(
            low=torch.tensor(
                [b[0] for b in prior_bounds], dtype=torch.float32, device=self.device
            ),
            high=torch.tensor(
                [b[1] for b in prior_bounds], dtype=torch.float32, device=self.device
            ),
            device=str(self.device),
        )

        # Load cached training simulations or generate and cache new ones
        theta, x = self.generate_or_load_training_data(
            prior=prior,
            prior_bounds=prior_bounds,
            n_simulations=n_simulations,
            n_time_steps=n_time_steps,
            force_resimulate=force_resimulate,
        )

        # Build embedding network
        embedding_net = build_embedding_network(
            embedding_type, n_time_steps, self.device
        )

        # Train NPE on log1p-transformed counts to stabilize heavy-tailed spikes
        inference, posterior = train_npe(
            prior=prior,
            thetas=theta,
            xs=torch.log1p(x),
            embedding_net=embedding_net,
            device=self.device,
            training_batch_size=batch_size,
            max_num_epochs=max_num_epochs,
        )

        if verbose:
            print("  Training complete!")

        # Save the trained model
        model_data = {
            "posterior": posterior,
            "inference": inference,
            "embedding_net": embedding_net,
            "prior_bounds": prior_bounds,
            "x_transform": "log1p",
            "embedding_type": embedding_type,
            "n_simulations": n_simulations,
            "n_time_steps": n_time_steps,
            "max_num_epochs": max_num_epochs,
            "training_batch_size": batch_size,
        }

        self.save_trained_model(
            posterior,
            inference,
            embedding_net,
            prior_bounds,
            embedding_type,
            n_simulations,
            n_time_steps,
            max_num_epochs,
            training_batch_size=batch_size,
        )

        self.trained_posterior = posterior
        self.model_metadata = model_data

        return model_data

    def run_single_ricker_simulation(
        self,
        sim_id: int,
        true_params: torch.Tensor,
        inference,
        posterior,
        n_posterior_samples: int = 5000,
        n_time_steps: int = 250,
        verbose: bool = False,
    ) -> Dict:
        """
        Run single SBI simulation for Ricker model using pre-trained posterior.

        Parameters:
        -----------
        sim_id : int
            Simulation identifier.
        true_params : torch.Tensor
            True parameters [r, sigma, phi].
        inference
            Trained inference object.
        posterior
            Pre-trained posterior object.
        n_posterior_samples : int
            Number of posterior samples.
        n_time_steps : int
            Number of time steps to simulate.
        verbose : bool
            Print detailed progress.

        Returns:
        --------
        result : dict
            Dictionary containing true parameters, estimates, and errors.
        """
        if verbose:
            print(f"\nSimulation {sim_id}")
            print(
                f"  True params: r={true_params[0]:.3f}, sigma={true_params[1]:.3f}, phi={true_params[2]:.3f}"
            )

        # Generate observation from true parameters
        # Move params to device first, then simulate on that device
        true_params = true_params.to(self.device)
        x_obs = ricker_simulator(
            true_params, n_time_steps=n_time_steps, device=self.device
        )

        # Ensure inference device is set correctly
        if hasattr(inference, "_device"):
            inference._device = str(self.device)

        # Sample from posterior using the same log1p transform applied during training
        posterior_samples = sample_posterior(
            inference, posterior, torch.log1p(x_obs), n_posterior_samples
        )

        # Compute credible intervals
        param_names = [
            "r (growth rate)",
            "sigma (growth noise)",
            "phi (sampling noise)",
        ]
        credible_intervals = compute_credible_intervals(
            posterior_samples, true_params, param_names
        )

        # Extract results
        posterior_samples_np = posterior_samples.cpu().numpy()

        # Compute estimates
        estimates_mean = posterior_samples_np.mean(axis=0)
        estimates_median = np.median(posterior_samples_np, axis=0)
        estimates_std = posterior_samples_np.std(axis=0)

        # Compute errors
        true_params_np = true_params.cpu().numpy()
        error_mean = np.abs(estimates_mean - true_params_np)
        error_median = np.abs(estimates_median - true_params_np)
        mae = credible_intervals["mae"]

        # Check coverage (true params in 90% CI)
        coverage = {
            "r": credible_intervals["r (growth rate)"]["in_90_ci"],
            "sigma": credible_intervals["sigma (growth noise)"]["in_90_ci"],
            "phi": credible_intervals["phi (sampling noise)"]["in_90_ci"],
        }

        # Store result
        result = {
            "sim_id": sim_id,
            "true_r": float(true_params[0]),
            "true_sigma": float(true_params[1]),
            "true_phi": float(true_params[2]),
            "est_r_mean": float(estimates_mean[0]),
            "est_sigma_mean": float(estimates_mean[1]),
            "est_phi_mean": float(estimates_mean[2]),
            "est_r_median": float(estimates_median[0]),
            "est_sigma_median": float(estimates_median[1]),
            "est_phi_median": float(estimates_median[2]),
            "est_r_std": float(estimates_std[0]),
            "est_sigma_std": float(estimates_std[1]),
            "est_phi_std": float(estimates_std[2]),
            "error_r_mean": float(error_mean[0]),
            "error_sigma_mean": float(error_mean[1]),
            "error_phi_mean": float(error_mean[2]),
            "error_r_median": float(error_median[0]),
            "error_sigma_median": float(error_median[1]),
            "error_phi_median": float(error_median[2]),
            "mae": float(mae),
            "coverage_r": bool(coverage["r"]),
            "coverage_sigma": bool(coverage["sigma"]),
            "coverage_phi": bool(coverage["phi"]),
            "coverage_all": bool(all(coverage.values())),
            "n_posterior_samples": n_posterior_samples,
            "n_time_steps": n_time_steps,
        }

        if verbose:
            print(
                f"  Estimates (mean): r={estimates_mean[0]:.3f}, sigma={estimates_mean[1]:.3f}, phi={estimates_mean[2]:.3f}"
            )
            print(f"  MAE: {mae:.4f}")
            print(f"  Coverage: {coverage}")

        return result

    def run_ricker_simulation_batch(
        self,
        sim_ids: list[int],
        true_params_batch: np.ndarray,
        posterior_conditioned,
        n_posterior_samples: int = 5000,
        n_time_steps: int = 250,
        max_sampling_total_samples: int = 320_000,
    ) -> list[dict]:
        """Run a batch of Ricker recovery experiments in parallel on the device.

        Args:
            sim_ids: Simulation identifiers for the batch.
            true_params_batch: Array of shape ``(batch_size, 3)`` containing
                ``[r, sigma, phi]`` for each experiment.
            posterior_conditioned: Pre-built sbi posterior object.
            n_posterior_samples: Number of posterior samples per experiment.
            n_time_steps: Number of time steps to simulate.
            max_sampling_total_samples: Maximum total candidate draws
                ``active_batch * draw_per_obs`` per GPU forward pass.

        Returns:
            List of result dictionaries matching ``run_single_ricker_simulation``.
        """
        true_np = np.asarray(true_params_batch, dtype=np.float32)
        x_obs_batch = ricker_simulator_batch(
            true_np, n_time_steps=n_time_steps, device=self.device
        )
        posterior_samples = sample_posterior_batched(
            posterior_conditioned,
            torch.log1p(x_obs_batch),
            n_samples=n_posterior_samples,
            max_total_samples=max_sampling_total_samples,
        )

        samples_np = posterior_samples.detach().cpu().numpy()
        means = samples_np.mean(axis=0)
        stds = samples_np.std(axis=0)
        q05, medians, q95 = np.percentile(samples_np, [5, 50, 95], axis=0)

        err_mean = np.abs(means - true_np)
        err_median = np.abs(medians - true_np)
        maes = err_mean.mean(axis=1)
        in_90_ci = (q05 <= true_np) & (true_np <= q95)

        batch_results: list[dict] = []
        for idx, sim_id in enumerate(sim_ids):
            cov_r = bool(in_90_ci[idx, 0])
            cov_sigma = bool(in_90_ci[idx, 1])
            cov_phi = bool(in_90_ci[idx, 2])
            batch_results.append(
                {
                    "sim_id": sim_id,
                    "true_r": float(true_np[idx, 0]),
                    "true_sigma": float(true_np[idx, 1]),
                    "true_phi": float(true_np[idx, 2]),
                    "est_r_mean": float(means[idx, 0]),
                    "est_sigma_mean": float(means[idx, 1]),
                    "est_phi_mean": float(means[idx, 2]),
                    "est_r_median": float(medians[idx, 0]),
                    "est_sigma_median": float(medians[idx, 1]),
                    "est_phi_median": float(medians[idx, 2]),
                    "est_r_std": float(stds[idx, 0]),
                    "est_sigma_std": float(stds[idx, 1]),
                    "est_phi_std": float(stds[idx, 2]),
                    "error_r_mean": float(err_mean[idx, 0]),
                    "error_sigma_mean": float(err_mean[idx, 1]),
                    "error_phi_mean": float(err_mean[idx, 2]),
                    "error_r_median": float(err_median[idx, 0]),
                    "error_sigma_median": float(err_median[idx, 1]),
                    "error_phi_median": float(err_median[idx, 2]),
                    "mae": float(maes[idx]),
                    "coverage_r": cov_r,
                    "coverage_sigma": cov_sigma,
                    "coverage_phi": cov_phi,
                    "coverage_all": bool(cov_r and cov_sigma and cov_phi),
                    "n_posterior_samples": n_posterior_samples,
                    "n_time_steps": n_time_steps,
                }
            )
        return batch_results

    def run_ricker_parameter_recovery(
        self,
        n_experiments: int,
        param_ranges: Optional[Dict[str, Tuple[float, float]]] = None,
        n_simulations: int = 2000,
        n_posterior_samples: int = 5000,
        embedding_type: str = "cnn",
        n_time_steps: int = 250,
        max_num_epochs: int = 100,
        training_batch_size: Optional[int] = None,
        eval_batch_size: Optional[int] = None,
        max_sampling_total_samples: int = 320_000,
        force_retrain: bool = False,
        force_resimulate: bool = False,
        verbose: bool = True,
        save_results: bool = True,
        **kwargs,
    ) -> pd.DataFrame:
        """Run multiple SBI experiments with random Ricker parameters.

        Args:
            n_experiments: Number of experiments to run.
            param_ranges: Dictionary with ``'r'``, ``'sigma'``, ``'phi'`` keys
                mapping to ``(min, max)`` tuples. Uses default ranges if ``None``.
            n_simulations: Number of training simulations (if training a new model).
            n_posterior_samples: Number of posterior samples per experiment.
            embedding_type: ``'cnn'`` or ``'transformer'``.
            n_time_steps: Number of time steps to simulate.
            max_num_epochs: Maximum training epochs (if training a new model).
            training_batch_size: Training batch size, or ``None`` to auto-select.
            eval_batch_size: Number of test observations to sample simultaneously
                on the device, or ``None`` to auto-select (64 on GPU, 8 on CPU).
            max_sampling_total_samples: Maximum total candidate samples per GPU
                forward pass during batched rejection sampling.
            force_retrain: Force retraining even if a saved model exists.
            force_resimulate: Force regenerating training simulations even if
                cached data exists.
            verbose: Print per-experiment progress.
            save_results: Save results to CSV.
            **kwargs: Additional unused keyword arguments.

        Returns:
            DataFrame with all parameter recovery results.
        """
        if param_ranges is None:
            param_ranges = {
                "r": (1.0, 100.0),
                "sigma": (0.05, 1.0),
                "phi": (1.0, 50.0),
            }

        batch_size = (
            eval_batch_size
            if eval_batch_size is not None
            else choose_evaluation_batch_size(n_experiments, self.device)
        )

        print(
            f"Starting {n_experiments} parameter recovery experiments for Ricker model"
        )
        print("Parameter ranges:")
        print(f"  r: {param_ranges['r']}")
        print(f"  sigma: {param_ranges['sigma']}")
        print(f"  phi: {param_ranges['phi']}")
        print(f"Device: {self.device}")
        print(f"Evaluation batch size: {batch_size}")
        print("=" * 70)

        # Train or load the posterior ONCE
        prior_bounds = [
            param_ranges["r"],
            param_ranges["sigma"],
            param_ranges["phi"],
        ]

        model_data = self.train_or_load_posterior(
            prior_bounds=prior_bounds,
            n_simulations=n_simulations,
            embedding_type=embedding_type,
            n_time_steps=n_time_steps,
            max_num_epochs=max_num_epochs,
            training_batch_size=training_batch_size,
            force_retrain=force_retrain,
            force_resimulate=force_resimulate,
            verbose=verbose,
        )

        inference = model_data["inference"]
        posterior = model_data["posterior"]
        print(f"\nUsing trained posterior for all {n_experiments} experiments")
        print("=" * 70)

        results = []

        if n_experiments > 0:
            if hasattr(inference, "_device"):
                inference._device = str(self.device)
            posterior_conditioned = inference.build_posterior(posterior)

            all_true_params = np.column_stack(
                [
                    np.random.uniform(*param_ranges["r"], size=n_experiments),
                    np.random.uniform(*param_ranges["sigma"], size=n_experiments),
                    np.random.uniform(*param_ranges["phi"], size=n_experiments),
                ]
            ).astype(np.float32)

            for start in range(0, n_experiments, batch_size):
                end = min(start + batch_size, n_experiments)
                sim_ids = list(range(start, end))
                batch_params = all_true_params[start:end]

                try:
                    batch_results = self.run_ricker_simulation_batch(
                        sim_ids=sim_ids,
                        true_params_batch=batch_params,
                        posterior_conditioned=posterior_conditioned,
                        n_posterior_samples=n_posterior_samples,
                        n_time_steps=n_time_steps,
                        max_sampling_total_samples=max_sampling_total_samples,
                    )
                    results.extend(batch_results)
                    if verbose:
                        for result in batch_results:
                            print(
                                f"[{result['sim_id'] + 1}/{n_experiments}] "
                                f"✓ Complete - MAE: {result['mae']:.4f}, "
                                f"Coverage: {result['coverage_all']}"
                            )
                except Exception as batch_err:
                    print(
                        f"  ✗ Batch [{start}:{end}] failed ({batch_err}); "
                        "falling back to single-experiment mode."
                    )
                    for sim_id, params_row in zip(sim_ids, batch_params):
                        try:
                            result = self.run_single_ricker_simulation(
                                sim_id=sim_id,
                                true_params=torch.tensor(
                                    params_row,
                                    dtype=torch.float32,
                                    device=self.device,
                                ),
                                inference=inference,
                                posterior=posterior,
                                n_posterior_samples=n_posterior_samples,
                                n_time_steps=n_time_steps,
                                verbose=False,
                            )
                            results.append(result)
                        except Exception as e:
                            print(f"  ✗ Error in experiment {sim_id}: {str(e)}")
                            continue

                if (end // 1000) > (start // 1000) or end == n_experiments:
                    print(
                        f"Processed {end}/{n_experiments} ({end / n_experiments:.0%})"
                    )

        # Convert to DataFrame
        results_df = pd.DataFrame(results)

        # Save results
        if save_results and len(results) > 0:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"ricker_recovery_{timestamp}.csv"
            filepath = self.output_dir / filename
            results_df.to_csv(filepath, index=False)
            print(f"\nResults saved to: {filepath}")

        # Print summary statistics
        if len(results) > 0:
            self._print_summary_statistics(results_df)

        self.results = results
        return results_df

    def _print_summary_statistics(self, results_df: pd.DataFrame):
        """Print summary statistics of parameter recovery results."""
        print("\n" + "=" * 70)
        print("SUMMARY STATISTICS")
        print("=" * 70)

        print(f"\nNumber of experiments: {len(results_df)}")

        # Overall MAE
        print("\nMean Absolute Error (MAE):")
        print(f"  Mean: {results_df['mae'].mean():.4f}")
        print(f"  Std:  {results_df['mae'].std():.4f}")
        print(f"  Min:  {results_df['mae'].min():.4f}")
        print(f"  Max:  {results_df['mae'].max():.4f}")

        # Coverage rates
        print("\nCoverage (% of true params in 90% CI):")
        print(f"  r:     {results_df['coverage_r'].mean() * 100:.1f}%")
        print(f"  sigma: {results_df['coverage_sigma'].mean() * 100:.1f}%")
        print(f"  phi:   {results_df['coverage_phi'].mean() * 100:.1f}%")
        print(f"  All:   {results_df['coverage_all'].mean() * 100:.1f}%")

        # Per-parameter errors (using mean estimates)
        print("\nPer-parameter Mean Absolute Error:")
        print(
            f"  r:     {results_df['error_r_mean'].mean():.4f} ± {results_df['error_r_mean'].std():.4f}"
        )
        print(
            f"  sigma: {results_df['error_sigma_mean'].mean():.4f} ± {results_df['error_sigma_mean'].std():.4f}"
        )
        print(
            f"  phi:   {results_df['error_phi_mean'].mean():.4f} ± {results_df['error_phi_mean'].std():.4f}"
        )

        # Relative errors
        print("\nRelative Error (% of true value):")
        for param in ["r", "sigma", "phi"]:
            rel_error = (
                results_df[f"error_{param}_mean"] / results_df[f"true_{param}"]
            ).mean() * 100
            print(f"  {param}: {rel_error:.1f}%")

        print("=" * 70)

    def save_metadata(self, metadata: Dict, filename: str = "metadata.json"):
        """
        Save metadata about the simulation run.

        Parameters:
        -----------
        metadata : dict
            Dictionary containing metadata.
        filename : str
            Filename for metadata file.
        """
        filepath = self.output_dir / filename
        with open(filepath, "w") as f:
            json.dump(metadata, f, indent=2)
        print(f"Metadata saved to: {filepath}")


def run_ricker_recovery_experiment(
    n_experiments: int = 10,
    output_dir: Optional[str] = None,
    models_dir: Optional[str] = None,
    n_simulations: int = 2000,
    n_posterior_samples: int = 5000,
    embedding_type: str = "cnn",
    n_time_steps: int = 250,
    max_num_epochs: int = 100,
    training_batch_size: Optional[int] = None,
    eval_batch_size: Optional[int] = None,
    max_sampling_total_samples: int = 320_000,
    param_ranges: Optional[Dict[str, Tuple[float, float]]] = None,
    force_retrain: bool = False,
    force_resimulate: bool = False,
    device: Optional[torch.device | str] = None,
    random_seed: Optional[int] = None,
    verbose: bool = True,
) -> pd.DataFrame:
    """Run Ricker parameter recovery experiments with a reusable posterior.

    The neural network is trained once and reused for all experiments, since it
    learns the relationship between parameters and observations across the
    entire prior range.

    Args:
        n_experiments: Number of experiments to run.
        output_dir: Directory to save results.
        models_dir: Directory to save trained models. Checks ``MODELS_DIR`` if ``None``.
        n_simulations: Number of training simulations (if training a new model).
        n_posterior_samples: Number of posterior samples per experiment.
        embedding_type: ``'cnn'`` or ``'transformer'``.
        n_time_steps: Number of time steps to simulate.
        max_num_epochs: Maximum training epochs (if training a new model).
        training_batch_size: Training batch size, or ``None`` to auto-select.
        eval_batch_size: Number of test observations to sample simultaneously on
            the device, or ``None`` to auto-select (64 on GPU, 8 on CPU).
        max_sampling_total_samples: Maximum total candidate samples per GPU
            forward pass during batched rejection sampling.
        param_ranges: Custom parameter ranges dictionary, or ``None`` for defaults.
        force_retrain: Force retraining even if a saved model exists.
        force_resimulate: Force regenerating training simulations even if cached
            data exists.
        device: Device to use, or ``None`` to auto-select CUDA, MPS, or CPU.
        random_seed: Random seed for reproducibility.
        verbose: Print progress.

    Returns:
        DataFrame with all parameter recovery results.
    """
    resolved_param_ranges = (
        param_ranges
        if param_ranges is not None
        else {
            "r": (1.0, 100.0),
            "sigma": (0.05, 1.0),
            "phi": (1.0, 50.0),
        }
    )

    # Create harness
    harness = SBISimulationHarness(
        output_dir=output_dir,
        models_dir=models_dir,
        device=device,
        random_seed=random_seed,
    )

    resolved_eval_batch_size = (
        eval_batch_size
        if eval_batch_size is not None
        else choose_evaluation_batch_size(n_experiments, harness.device)
    )

    # Run experiments
    results_df = harness.run_ricker_parameter_recovery(
        n_experiments=n_experiments,
        param_ranges=resolved_param_ranges,
        n_simulations=n_simulations,
        n_posterior_samples=n_posterior_samples,
        embedding_type=embedding_type,
        n_time_steps=n_time_steps,
        max_num_epochs=max_num_epochs,
        training_batch_size=training_batch_size,
        eval_batch_size=resolved_eval_batch_size,
        max_sampling_total_samples=max_sampling_total_samples,
        force_retrain=force_retrain,
        force_resimulate=force_resimulate,
        verbose=verbose,
        save_results=True,
    )

    # Save metadata
    metadata = {
        "n_experiments": n_experiments,
        "n_simulations": n_simulations,
        "n_posterior_samples": n_posterior_samples,
        "embedding_type": embedding_type,
        "n_time_steps": n_time_steps,
        "max_num_epochs": max_num_epochs,
        "training_batch_size": (
            harness.model_metadata.get("training_batch_size")
            if harness.model_metadata
            else training_batch_size
        ),
        "eval_batch_size": resolved_eval_batch_size,
        "max_sampling_total_samples": max_sampling_total_samples,
        "param_ranges": resolved_param_ranges,
        "device": str(harness.device),
        "random_seed": random_seed,
        "timestamp": datetime.now().isoformat(),
    }
    harness.save_metadata(metadata)

    return results_df


# ============================================================================
# Example Usage
# ============================================================================

if __name__ == "__main__":
    # Example: Run 5 parameter recovery experiments
    print("Running Ricker parameter recovery experiments...")
    print("=" * 70)

    results = run_ricker_recovery_experiment(
        n_experiments=100000,
        output_dir="sbi_simulations",
        n_simulations=1000000,
        n_posterior_samples=10000,
        embedding_type="cnn",
        n_time_steps=250,
        max_num_epochs=100,  # Reduced for faster testing
        random_seed=42,
        verbose=False,
        device=None,  # Auto-select CUDA or MPS GPU if available, otherwise CPU
    )

    print("\n" + "=" * 70)
    print("Experiments complete!")
    print(f"Results shape: {results.shape}")
    print("\nFirst few results:")
    print(
        results[
            [
                "sim_id",
                "true_r",
                "est_r_mean",
                "error_r_mean",
                "mae",
                "coverage_all",
            ]
        ].head()
    )
