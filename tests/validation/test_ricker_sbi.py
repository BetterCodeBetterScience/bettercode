"""Regression coverage for Ricker SBI parameterization across code and notebook."""

import ast
import json
import os
import pickle
import warnings
from pathlib import Path

import numpy as np
import pytest
import torch
from sbi.utils import BoxUniform

from bettercode import sbi_simulation_harness, sbi_timeseries
from bettercode.sbi_simulation_harness import SBISimulationHarness
from bettercode.sbi_timeseries import (
    choose_evaluation_batch_size,
    choose_training_batch_size,
    get_default_device,
    ricker_model,
    ricker_simulator,
    ricker_simulator_batch,
    run_damped_oscillator_sbi,
    run_ricker_sbi,
    sample_posterior_batched,
)

ROOT = Path(__file__).resolve().parents[2]
EXPECTED_LOW = [1.0, 0.05, 1.0]
EXPECTED_HIGH = [100.0, 1.0, 50.0]


def _extract_functions(source: str, names: set[str], origin: str) -> dict[str, object]:
    """Compile selected top-level function definitions from Python source."""
    nodes = [
        node
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef) and node.name in names
    ]
    namespace: dict[str, object] = {"np": np, "torch": torch}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), origin, "exec"), namespace)
    return namespace


def _extract_prior_bounds(source: str) -> tuple[list[float], list[float]]:
    """Extract literal low and high lists from a BoxUniform(...) call in Python source."""
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "BoxUniform"
        ):
            kw = {k.arg: k.value for k in node.keywords}
            low = ast.literal_eval(kw["low"].args[0])
            high = ast.literal_eval(kw["high"].args[0])
            return [float(x) for x in low], [float(x) for x in high]
    raise AssertionError("No BoxUniform(...) call found")


def _load_notebook_cells() -> list[str]:
    """Return code cell sources from notebooks/ch-09/sbi_example.ipynb."""
    notebook = json.loads((ROOT / "notebooks/ch-09/sbi_example.ipynb").read_text())
    return [
        "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
        for cell in notebook["cells"]
        if cell["cell_type"] == "code"
    ]


@pytest.fixture(params=["module", "script", "notebook"])
def ricker_impl(request):
    """Return the ricker_simulator callable from each source location."""
    if request.param == "module":
        return ricker_simulator
    if request.param == "script":
        script = ROOT / "notebooks/other/sbi_example.py"
        ns = _extract_functions(
            script.read_text(), {"ricker_model", "ricker_simulator"}, str(script)
        )
        return ns["ricker_simulator"]
    cell = next(c for c in _load_notebook_cells() if "def ricker_simulator(" in c)
    ns = _extract_functions(
        cell, {"ricker_model", "ricker_simulator"}, "sbi_example.ipynb"
    )
    return ns["ricker_simulator"]


@pytest.fixture(params=["script", "notebook"])
def prior_source(request):
    """Return the Python source snippet defining the BoxUniform prior."""
    if request.param == "script":
        return (ROOT / "notebooks/other/sbi_example.py").read_text()
    return next(c for c in _load_notebook_cells() if "BoxUniform(" in c)


def test_ricker_low_growth_rate_counts(ricker_impl):
    """Low growth rate r=1.2 with default starting_n=1.0 avoids the zero-count crash."""
    np.random.seed(42)
    params = torch.tensor([1.2, 0.3, 10.0])
    counts = ricker_impl(params)
    assert counts.shape == (250,)
    assert int(counts[0]) > 0
    assert int((counts > 0).sum()) > 100


def test_box_uniform_prior(prior_source):
    """BoxUniform prior definitions across script and notebook use sigma in [0.05, 1.0]."""
    low, high = _extract_prior_bounds(prior_source)
    assert low == pytest.approx(EXPECTED_LOW)
    assert high == pytest.approx(EXPECTED_HIGH)


def test_run_ricker_sbi_prior(monkeypatch):
    """run_ricker_sbi forwards starting_n=1.0, sigma prior [0.05, 1.0], and log1p transform."""
    captured = {}

    def fake_run(**kwargs):
        captured.update(kwargs)
        return {}

    monkeypatch.setattr(sbi_timeseries, "run_sbi_timeseries", fake_run)
    run_ricker_sbi()
    low, high = captured["prior_bounds"]
    assert low.tolist() == pytest.approx(EXPECTED_LOW)
    assert high.tolist() == pytest.approx(EXPECTED_HIGH)
    assert captured["x_transform"] is torch.log1p
    np.random.seed(42)
    counts = captured["simulator"](torch.tensor([1.2, 0.3, 10.0]))
    assert int(counts[0]) > 0

    captured.clear()
    run_damped_oscillator_sbi()
    assert "x_transform" not in captured


@pytest.mark.parametrize("source_name", ["script", "notebook"])
def test_sbi_log1p_inputs(source_name):
    """Script and notebook apply torch.log1p to both xs and x_obs."""
    if source_name == "script":
        src = (ROOT / "notebooks/other/sbi_example.py").read_text()
    else:
        src = "\n".join(_load_notebook_cells())
    assert "append_simulations(thetas, torch.log1p(xs))" in src
    assert "x=torch.log1p(x_obs)" in src


def test_harness_log1p_transform(tmp_path, monkeypatch):
    """Harness transforms both training xs and observed x_obs with torch.log1p."""
    harness = SBISimulationHarness(
        output_dir=str(tmp_path / "out"),
        models_dir=str(tmp_path / "models"),
        device=torch.device("cpu"),
        random_seed=42,
    )
    raw_x = torch.tensor([[0.0, 9.0, 99.0]])
    captured = {}

    monkeypatch.setattr(
        sbi_simulation_harness,
        "generate_training_data",
        lambda prior, sim, n, dev: (torch.ones((1, 3)), raw_x.clone()),
    )
    monkeypatch.setattr(
        sbi_simulation_harness, "build_embedding_network", lambda *a, **kw: None
    )

    def fake_train_npe(**kwargs):
        captured["train_xs"] = kwargs["xs"]
        return object(), object()

    monkeypatch.setattr(sbi_simulation_harness, "train_npe", fake_train_npe)
    monkeypatch.setattr(harness, "save_trained_model", lambda *a, **kw: None)

    harness.train_or_load_posterior(
        prior_bounds=[(1.0, 100.0), (0.05, 1.0), (1.0, 50.0)],
        n_simulations=1,
        n_time_steps=3,
        force_retrain=True,
        verbose=False,
    )
    assert torch.allclose(captured["train_xs"], torch.log1p(raw_x))

    raw_obs = torch.tensor([0.0, 9.0, 99.0])
    monkeypatch.setattr(
        sbi_simulation_harness, "ricker_simulator", lambda *a, **kw: raw_obs.clone()
    )

    def fake_sample_posterior(inference, posterior, x_obs, n_samples):
        captured["obs_x"] = x_obs
        return torch.ones((10, 3))

    monkeypatch.setattr(
        sbi_simulation_harness, "sample_posterior", fake_sample_posterior
    )
    harness.run_single_ricker_simulation(
        sim_id=0,
        true_params=torch.tensor([44.0, 0.3, 10.0]),
        inference=object(),
        posterior=object(),
        n_posterior_samples=10,
        n_time_steps=3,
    )
    assert torch.allclose(captured["obs_x"], torch.log1p(raw_obs))


def test_harness_sigma_prior(tmp_path, monkeypatch):
    """Harness random draws and parameter recovery default to sigma in (0.05, 1.0)."""
    harness = SBISimulationHarness(
        output_dir=str(tmp_path / "out"),
        models_dir=str(tmp_path / "models"),
        device=torch.device("cpu"),
        random_seed=42,
    )
    sigmas = [float(harness.generate_random_ricker_params()[1]) for _ in range(200)]
    assert min(sigmas) >= 0.05
    assert max(sigmas) <= 1.0

    captured = {}

    def fake_train_or_load(**kwargs):
        captured.update(kwargs)
        return {"inference": None, "posterior": None}

    monkeypatch.setattr(harness, "train_or_load_posterior", fake_train_or_load)
    harness.run_ricker_parameter_recovery(n_experiments=0, save_results=False)
    assert captured["prior_bounds"] == [(1.0, 100.0), (0.05, 1.0), (1.0, 50.0)]


def test_prior_underflow_rate():
    """Draws from the narrowed prior avoid widespread float64 N == 0.0 underflow."""
    torch.manual_seed(0)
    np.random.seed(0)
    prior = BoxUniform(
        low=torch.tensor(EXPECTED_LOW),
        high=torch.tensor(EXPECTED_HIGH),
    )
    n_draws = 5000
    thetas = prior.sample((n_draws,))
    underflows = 0
    for theta in thetas:
        r, sigma, phi = float(theta[0]), float(theta[1]), float(theta[2])
        N = 1.0
        for _ in range(250):
            N, _ = ricker_model(N, r, sigma, phi)
            if N == 0.0:
                underflows += 1
                break
    assert underflows / n_draws < 0.002


def test_cached_model_metadata_mismatch(tmp_path):
    """Cached posterior with stale prior bounds or missing log1p transform is rejected."""
    harness = SBISimulationHarness(
        output_dir=str(tmp_path / "out"),
        models_dir=str(tmp_path / "models"),
        device=torch.device("cpu"),
    )
    old_bounds = [(1.0, 100.0), (0.1, 5.0), (1.0, 50.0)]
    new_bounds = [(1.0, 100.0), (0.05, 1.0), (1.0, 50.0)]
    model_path = harness._get_model_filepath("cnn", 2000, 250, old_bounds)

    with open(model_path, "wb") as f:
        pickle.dump({"prior_bounds": old_bounds, "x_transform": "log1p"}, f)
    assert harness.load_trained_model("cnn", 2000, 250, new_bounds) is None

    with open(model_path, "wb") as f:
        pickle.dump({"prior_bounds": new_bounds}, f)
    assert harness.load_trained_model("cnn", 2000, 250, new_bounds) is None


def test_get_default_device_priority(monkeypatch):
    """Device auto-detection prefers CUDA, then MPS (enabling fallback), then CPU."""
    monkeypatch.delenv("PYTORCH_ENABLE_MPS_FALLBACK", raising=False)

    monkeypatch.setattr(torch.cuda, "is_available", lambda: True)
    monkeypatch.setattr(torch.cuda, "current_device", lambda: 0)
    monkeypatch.setattr(torch.backends.mps, "is_available", lambda: True)
    assert get_default_device() == torch.device("cuda:0")

    monkeypatch.setattr(torch.cuda, "is_available", lambda: False)
    assert get_default_device() == torch.device("mps:0")
    assert os.environ.get("PYTORCH_ENABLE_MPS_FALLBACK") == "1"

    monkeypatch.setattr(torch.backends.mps, "is_available", lambda: False)
    assert get_default_device() == torch.device("cpu")

    monkeypatch.delenv("PYTORCH_ENABLE_MPS_FALLBACK", raising=False)
    assert get_default_device("mps") == torch.device("mps:0")
    assert os.environ.get("PYTORCH_ENABLE_MPS_FALLBACK") == "1"


def test_choose_training_batch_size():
    """Batch size scales with dataset size and accelerator type without exceeding data."""
    assert choose_training_batch_size(1, "cpu") == 1
    assert choose_training_batch_size(20, "mps:0") == 20
    assert choose_training_batch_size(2000, "mps:0") == 64
    assert choose_training_batch_size(4000, "mps:0") == 128
    assert choose_training_batch_size(10000, "mps:0") == 256
    assert choose_training_batch_size(1000000, "mps:0") == 512
    assert choose_training_batch_size(1000000, "cuda:0") == 512
    assert choose_training_batch_size(1000000, "cpu") == 128


def test_harness_training_batch_size(tmp_path, monkeypatch):
    """Harness uses auto-chosen batch size by default and respects explicit overrides."""
    harness = SBISimulationHarness(
        output_dir=str(tmp_path / "out"),
        models_dir=str(tmp_path / "models"),
        device="cpu",
    )
    seen_batch_sizes = []

    monkeypatch.setattr(
        sbi_simulation_harness,
        "generate_training_data",
        lambda prior, sim, n, dev: (torch.ones((10, 3)), torch.ones((10, 3))),
    )
    monkeypatch.setattr(
        sbi_simulation_harness, "build_embedding_network", lambda *a, **kw: None
    )

    def fake_train_npe(**kwargs):
        seen_batch_sizes.append(kwargs["training_batch_size"])
        return object(), object()

    monkeypatch.setattr(sbi_simulation_harness, "train_npe", fake_train_npe)
    monkeypatch.setattr(harness, "save_trained_model", lambda *a, **kw: None)

    bounds = [(1.0, 100.0), (0.05, 1.0), (1.0, 50.0)]
    harness.train_or_load_posterior(
        prior_bounds=bounds,
        n_simulations=10000,
        n_time_steps=3,
        force_retrain=True,
        verbose=False,
    )
    harness.train_or_load_posterior(
        prior_bounds=bounds,
        n_simulations=10000,
        n_time_steps=3,
        training_batch_size=256,
        force_retrain=True,
        verbose=False,
    )
    assert seen_batch_sizes == [128, 256]


@pytest.mark.skipif(
    not torch.backends.mps.is_available(), reason="MPS accelerator not available"
)
def test_mps_train_and_cross_device_reload(tmp_path):
    """MPS training runs without device warnings and checkpoints reload onto CPU."""
    models_dir = str(tmp_path / "models")
    bounds = [(1.0, 100.0), (0.05, 1.0), (1.0, 50.0)]

    mps_harness = SBISimulationHarness(
        output_dir=str(tmp_path / "mps_out"),
        models_dir=models_dir,
        device=None,
        random_seed=42,
    )
    assert mps_harness.device.type == "mps"

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        model_data = mps_harness.train_or_load_posterior(
            prior_bounds=bounds,
            n_simulations=100,
            embedding_type="cnn",
            n_time_steps=250,
            max_num_epochs=2,
            force_retrain=True,
            verbose=False,
        )
    device_warnings = [
        str(w.message)
        for w in caught
        if "device" in str(w.message).lower()
        or "embedding net" in str(w.message).lower()
    ]
    assert device_warnings == []
    assert model_data["training_batch_size"] == 64

    posterior_cond = model_data["inference"].build_posterior(model_data["posterior"])
    batch_results = mps_harness.run_ricker_simulation_batch(
        sim_ids=[0, 1, 2, 3],
        true_params_batch=np.tile(np.array([[44.0, 0.3, 10.0]], dtype=np.float32), (4, 1)),
        posterior_conditioned=posterior_cond,
        n_posterior_samples=50,
        n_time_steps=250,
    )
    assert len(batch_results) == 4
    assert all(np.isfinite(row["mae"]) for row in batch_results)

    cpu_harness = SBISimulationHarness(
        output_dir=str(tmp_path / "cpu_out"),
        models_dir=models_dir,
        device="cpu",
        random_seed=42,
    )
    reloaded = cpu_harness.load_trained_model("cnn", 100, 250, bounds)
    assert reloaded is not None
    assert reloaded["inference"]._device == "cpu"

    result = cpu_harness.run_single_ricker_simulation(
        sim_id=0,
        true_params=torch.tensor([44.0, 0.3, 10.0]),
        inference=reloaded["inference"],
        posterior=reloaded["posterior"],
        n_posterior_samples=50,
        n_time_steps=250,
    )
    assert np.isfinite(result["mae"])


def test_training_data_cache(tmp_path, monkeypatch):
    """Training simulations are cached across retrain/embedding changes and isolated by prior."""
    harness = SBISimulationHarness(
        output_dir=str(tmp_path / "out"),
        models_dir=str(tmp_path / "models"),
        device="cpu",
    )
    call_count = 0
    seen_thetas = []

    def fake_generate(prior, sim, n, dev):
        nonlocal call_count
        call_count += 1
        theta = torch.full((n, 3), float(call_count), device=dev)
        x = torch.full((n, 5), float(call_count * 10), device=dev)
        return theta, x

    def fake_train_npe(**kwargs):
        seen_thetas.append(kwargs["thetas"].clone())
        return object(), object()

    monkeypatch.setattr(sbi_simulation_harness, "generate_training_data", fake_generate)
    monkeypatch.setattr(
        sbi_simulation_harness, "build_embedding_network", lambda *a, **kw: None
    )
    monkeypatch.setattr(sbi_simulation_harness, "train_npe", fake_train_npe)
    monkeypatch.setattr(harness, "save_trained_model", lambda *a, **kw: None)

    bounds_a = [(1.0, 100.0), (0.05, 1.0), (1.0, 50.0)]
    bounds_b = [(1.0, 50.0), (0.05, 1.0), (1.0, 50.0)]

    # First run generates and caches simulations
    harness.train_or_load_posterior(
        prior_bounds=bounds_a,
        n_simulations=8,
        embedding_type="cnn",
        n_time_steps=5,
        force_retrain=True,
        verbose=False,
    )
    assert call_count == 1

    # Different embedding / retrain with same config reuses cached simulations
    harness.train_or_load_posterior(
        prior_bounds=bounds_a,
        n_simulations=8,
        embedding_type="transformer",
        n_time_steps=5,
        force_retrain=True,
        verbose=False,
    )
    assert call_count == 1
    assert torch.equal(seen_thetas[0], seen_thetas[1])

    # Different prior bounds misses cache and writes a separate cache file
    harness.train_or_load_posterior(
        prior_bounds=bounds_b,
        n_simulations=8,
        embedding_type="cnn",
        n_time_steps=5,
        force_retrain=True,
        verbose=False,
    )
    assert call_count == 2
    assert not torch.equal(seen_thetas[0], seen_thetas[2])

    # force_resimulate regenerates even when cache exists
    harness.train_or_load_posterior(
        prior_bounds=bounds_a,
        n_simulations=8,
        embedding_type="cnn",
        n_time_steps=5,
        force_retrain=True,
        force_resimulate=True,
        verbose=False,
    )
    assert call_count == 3
    assert torch.equal(seen_thetas[3], torch.full((8, 3), 3.0))


def test_choose_evaluation_batch_size():
    """Evaluation batch size scales up on GPUs and stays bounded by n_experiments."""
    assert choose_evaluation_batch_size(1, "mps:0") == 1
    assert choose_evaluation_batch_size(16, "mps:0") == 16
    assert choose_evaluation_batch_size(1000, "mps:0") == 64
    assert choose_evaluation_batch_size(1000, "cuda:0") == 64
    assert choose_evaluation_batch_size(1000, "cpu") == 8
    assert choose_evaluation_batch_size(4, "cpu") == 4


def test_ricker_simulator_batch():
    """Vectorized Ricker simulator produces expected shape, dtype, and positive counts."""
    np.random.seed(42)
    params = np.array([[1.2, 0.3, 10.0], [44.0, 0.3, 10.0]], dtype=np.float32)
    counts = ricker_simulator_batch(params, n_time_steps=250, device=torch.device("cpu"))
    assert counts.shape == (2, 250)
    assert counts.dtype == torch.float32
    assert int(counts[0, 0]) > 0
    assert int((counts[0] > 0).sum()) > 100
    assert int((counts[1] > 0).sum()) > 100


def test_sample_posterior_batched_active_set():
    """Active-set batched sampling filters outside-prior draws and drops completed obs."""
    prior = BoxUniform(
        low=torch.tensor(EXPECTED_LOW),
        high=torch.tensor(EXPECTED_HIGH),
    )
    seen_batch_sizes = []

    class FakeEstimator:
        def eval(self):
            return self

        def sample(self, sample_shape, condition):
            n_draw = sample_shape[0]
            b = condition.shape[0]
            seen_batch_sizes.append(b)
            out = torch.zeros((n_draw, b, 3), dtype=torch.float32)
            for idx in range(b):
                # Condition marker 0 always produces valid draws; marker 1 is 50% valid
                if float(condition[idx, 0]) == 0.0:
                    out[:, idx, :] = torch.tensor([44.0, 0.3, 10.0])
                else:
                    out[:, idx, :] = torch.tensor([-5.0, 0.3, 10.0])
                    out[::2, idx, :] = torch.tensor([20.0, 0.4, 15.0])
            return out

    class FakePosterior:
        posterior_estimator = FakeEstimator()
        prior = BoxUniform(
            low=torch.tensor(EXPECTED_LOW),
            high=torch.tensor(EXPECTED_HIGH),
        )

    x_batch = torch.tensor([[0.0, 0.0], [1.0, 0.0]], dtype=torch.float32)
    samples = sample_posterior_batched(
        FakePosterior(), x_batch, n_samples=100, max_total_samples=2000
    )
    assert samples.shape == (100, 2, 3)
    # Round 1 evaluates both obs; obs 0 completes in round 1 so round 2 only evaluates obs 1
    assert seen_batch_sizes[0] == 2
    assert seen_batch_sizes[1] == 1
    assert torch.all(samples[:, 0, 0] == 44.0)
    assert torch.all(samples[:, 1, 0] == 20.0)
    assert torch.all(samples >= torch.tensor(EXPECTED_LOW))
    assert torch.all(samples <= torch.tensor(EXPECTED_HIGH))
    low_np, high_np = sbi_timeseries._extract_box_support_bounds(prior)
    assert np.allclose(low_np, EXPECTED_LOW)
    assert np.allclose(high_np, EXPECTED_HIGH)


def test_batched_parameter_recovery(tmp_path, monkeypatch):
    """Parameter recovery builds posterior once, uses log1p batches, and matches schema."""
    harness = SBISimulationHarness(
        output_dir=str(tmp_path / "out"),
        models_dir=str(tmp_path / "models"),
        device="cpu",
        random_seed=42,
    )
    build_calls = 0
    seen_x_batches = []

    class FakeInference:
        _device = "cpu"

        def build_posterior(self, posterior):
            nonlocal build_calls
            build_calls += 1
            return "built_posterior"

    monkeypatch.setattr(
        harness,
        "train_or_load_posterior",
        lambda **kw: {"inference": FakeInference(), "posterior": object()},
    )
    monkeypatch.setattr(
        sbi_simulation_harness,
        "ricker_simulator_batch",
        lambda params, n_time_steps=250, device=None: torch.full(
            (len(params), n_time_steps), 9.0, device=device
        ),
    )

    def fake_sample_batched(posterior_cond, x_batch, n_samples=5000, max_total_samples=320_000):
        assert posterior_cond == "built_posterior"
        seen_x_batches.append(x_batch.clone())
        batch_size = x_batch.shape[0]
        return torch.tensor([50.0, 0.5, 25.0]).view(1, 1, 3).expand(n_samples, batch_size, 3).clone()

    monkeypatch.setattr(
        sbi_simulation_harness, "sample_posterior_batched", fake_sample_batched
    )

    df = harness.run_ricker_parameter_recovery(
        n_experiments=5,
        n_posterior_samples=20,
        n_time_steps=4,
        eval_batch_size=3,
        save_results=False,
        verbose=False,
    )

    assert build_calls == 1
    assert [x.shape for x in seen_x_batches] == [(3, 4), (2, 4)]
    assert torch.allclose(seen_x_batches[0], torch.log1p(torch.full((3, 4), 9.0)))
    assert len(df) == 5
    assert list(df["sim_id"]) == [0, 1, 2, 3, 4]
    assert np.allclose(df["est_r_mean"], 50.0)
    assert np.allclose(df["est_sigma_median"], 0.5)
    assert np.allclose(df["est_phi_std"], 0.0)
