"""Regression coverage for CV routing in the book's signal-injection examples."""

import ast
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import numpy as np
import pytest
from sklearn.feature_selection import f_classif
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import PredefinedSplit, StratifiedShuffleSplit
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parents[2]
DEFINITIONS = {
    "SignalInjectionConfig",
    "SignalInjectionClassifier",
    "run_signal_injection",
}


@pytest.fixture(params=["script", "notebook", "chapter"])
def example(request):
    """Load actual example definitions without running data-dependent notebook cells."""
    script = ROOT / "notebooks/other/control_experiment_examples.py"
    source = script.read_text()
    if request.param == "notebook":
        notebook = json.loads(
            (ROOT / "notebooks/ch-09/control_experiment_examples.ipynb").read_text()
        )
        source = next(
            "".join(cell["source"])
            for cell in notebook["cells"]
            if "class SignalInjectionClassifier:" in "".join(cell.get("source", []))
        )
    nodes = [
        node
        for node in ast.parse(source).body
        if isinstance(node, (ast.ClassDef, ast.FunctionDef))
        and node.name in DEFINITIONS
    ]
    if request.param == "chapter":
        chapter = (ROOT / "latex/book-validation.tex").read_text()
        blocks = re.findall(
            r"\\begin\{lstlisting\}[^\n]*\n(.*?)\\end\{lstlisting\}",
            chapter,
            re.DOTALL,
        )
        wrapper = next(
            block for block in blocks if "def run_signal_injection(" in block
        )
        nodes = [node for node in nodes if node.name != "run_signal_injection"]
        nodes.extend(ast.parse(wrapper).body)
    namespace = {
        "np": np,
        "dataclass": dataclass,
        "Optional": Optional,
        "StratifiedShuffleSplit": StratifiedShuffleSplit,
        "SGDClassifier": SGDClassifier,
        "balanced_accuracy_score": balanced_accuracy_score,
        "StandardScaler": StandardScaler,
        "f_classif": f_classif,
    }
    exec(
        compile(ast.Module(body=nodes, type_ignores=[]), str(script), "exec"), namespace
    )
    return namespace


@pytest.fixture
def classification_data():
    """Provide two blocks with independently predictable decision-tree thresholds."""
    return np.arange(8.0).reshape(-1, 1), np.array([0, 0, 1, 1, 0, 0, 1, 1])


@pytest.mark.parametrize(
    ("folds", "threshold"),
    [([-1, -1, -1, -1, 0, 0, 0, 0], 1.5), ([0, 0, 0, 0, -1, -1, -1, -1], 5.5)],
)
def test_wrapper_uses_supplied_training_and_test_rows(
    example, classification_data, folds, threshold
):
    """Ignoring cv must fail because it trains on different rows and fold sizes."""
    X, y = classification_data
    model = DecisionTreeClassifier(max_depth=1, random_state=0)
    result = example["run_signal_injection"](
        X,
        y,
        model=model,
        cv=PredefinedSplit(folds),
        n_splits=2,
        scale_X=False,
        nfeatures_to_select=None,
    )
    assert model.tree_.n_node_samples[0] == 4
    assert model.tree_.threshold[0] == pytest.approx(threshold)
    assert result["train_balanced_accuracy"] == pytest.approx(1.0)
    assert result["test_balanced_accuracy"] == pytest.approx(0.5)


def test_wrapper_retains_default_splitter(example, classification_data):
    """Omitting cv retains stratified shuffle splitting with configured fold count."""
    X, y = classification_data
    config = example["SignalInjectionConfig"](n_splits=2)
    classifier = example["SignalInjectionClassifier"](config=config)
    assert isinstance(classifier.cv, StratifiedShuffleSplit)
    assert len(list(classifier.cv.split(X, y))) == 2
    model = DecisionTreeClassifier(max_depth=1, random_state=0)
    result = example["run_signal_injection"](
        X,
        y,
        model=model,
        n_splits=2,
        scale_X=False,
        nfeatures_to_select=None,
    )
    assert model.tree_.n_node_samples[0] == 5
    assert np.isfinite(result["test_balanced_accuracy"])
