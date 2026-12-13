"""Regression coverage for Ricker SBI parameterization across code, notebook, and chapter."""

import ast
import json
import pickle
import re
from pathlib import Path

import numpy as np
import pytest
import torch
from sbi.utils import BoxUniform

from bettercode import sbi_simulation_harness, sbi_timeseries
from bettercode.sbi_simulation_harness import SBISimulationHarness
from bettercode.sbi_timeseries import (
    ricker_model,
    ricker_simulator,
    run_damped_oscillator_sbi,
    run_ricker_sbi,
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


def _load_chapter_blocks() -> list[str]:
    """Return all lstlisting blocks from latex/book-validation.tex."""
    chapter = (ROOT / "latex/book-validation.tex").read_text()
    return re.findall(
        r"\\begin\{lstlisting\}[^\n]*\n(.*?)\\end\{lstlisting\}",
        chapter,
        re.DOTALL,
    )


def _load_notebook_cells() -> list[str]:
    """Return code cell sources from notebooks/ch-09/sbi_example.ipynb."""
    notebook = json.loads((ROOT / "notebooks/ch-09/sbi_example.ipynb").read_text())
    return [
        "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
        for cell in notebook["cells"]
        if cell["cell_type"] == "code"
    ]


@pytest.fixture(params=["module", "script", "notebook", "chapter"])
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
    if request.param == "notebook":
        cell = next(c for c in _load_notebook_cells() if "def ricker_simulator(" in c)
        ns = _extract_functions(
            cell, {"ricker_model", "ricker_simulator"}, "sbi_example.ipynb"
        )
        return ns["ricker_simulator"]
    block = next(b for b in _load_chapter_blocks() if "def ricker_simulator(" in b)
    ns = _extract_functions(
        block, {"ricker_model", "ricker_simulator"}, "book-validation.tex"
    )
    return ns["ricker_simulator"]


@pytest.fixture(params=["script", "notebook", "chapter"])
def prior_source(request):
    """Return the Python source snippet defining the BoxUniform prior."""
    if request.param == "script":
        return (ROOT / "notebooks/other/sbi_example.py").read_text()
    if request.param == "notebook":
        return next(c for c in _load_notebook_cells() if "BoxUniform(" in c)
    return next(b for b in _load_chapter_blocks() if "BoxUniform(" in b)


def test_ricker_low_growth_rate_counts(ricker_impl):
    """Low growth rate r=1.2 with default starting_n=1.0 avoids the zero-count crash."""
    np.random.seed(42)
    params = torch.tensor([1.2, 0.3, 10.0])
    counts = ricker_impl(params)
    assert counts.shape == (250,)
    assert int(counts[0]) > 0
    assert int((counts > 0).sum()) > 100


def test_box_uniform_prior(prior_source):
    """BoxUniform prior definitions across script, notebook, and chapter use sigma in [0.05, 1.0]."""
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


@pytest.mark.parametrize("source_name", ["script", "notebook", "chapter"])
def test_sbi_log1p_inputs(source_name):
    """Script, notebook, and chapter apply torch.log1p to both xs and x_obs."""
    if source_name == "script":
        src = (ROOT / "notebooks/other/sbi_example.py").read_text()
    elif source_name == "notebook":
        src = "\n".join(_load_notebook_cells())
    else:
        src = "\n".join(_load_chapter_blocks())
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
