import numpy as np
import pytest
from hypothesis import assume, given, seed, settings, strategies as st
from hypothesis.extra import numpy as nps
from scipy.stats import linregress

from bettercode.testing.linear_regression import _validate_input, linear_regression


# Test 1: Test the validation logic in isolation
@pytest.mark.parametrize(
    "X, y",
    [
        ([[0], [1], [2]], [0, 1, 2]),
        ([[0], [1], [2]], [4, 4, 4]),  # Constant y is valid
    ],
)
def test_validator_accepts_valid_data(X, y):
    """Accept finite data with a full-rank design, including constant responses."""
    _validate_input(np.array(X, dtype=float), np.array(y, dtype=float))


@pytest.mark.parametrize(
    "X, y",
    [
        ([[0], [np.nan], [2]], [0, 1, 2]),
        ([[0], [np.inf], [2]], [0, 1, 2]),
        ([[0], [-np.inf], [2]], [0, 1, 2]),
        ([[0], [1], [2]], [0, np.nan, 2]),
        ([[0], [1], [2]], [0, np.inf, 2]),
        ([[0], [1], [2]], [0, -np.inf, 2]),
        ([[1], [1], [1]], [0, 1, 2]),  # Singular with intercept
        ([[0, 0], [1, 2], [2, 4]], [0, 1, 2]),  # Dependent predictors
    ],
)
def test_validator_rejects_invalid_data(X, y):
    """Reject non-finite data and rank-deficient designs."""
    with pytest.raises(ValueError):
        _validate_input(np.array(X, dtype=float), np.array(y, dtype=float))


# Test 2: Test the algorithm's correctness, assuming valid input
@seed(42)
@settings(database=None)
@given(
    nps.arrays(np.float64, (10, 1), elements=st.floats(-1e6, 1e6)),
    nps.arrays(np.float64, (10,), elements=st.floats(-1e6, 1e6)),
)
def test_linear_regression_correctness(X, y):
    """Tests that our algorithm matches a reference implementation (scipy)."""
    # Use `hypothesis.assume` to filter out any edge cases the validator would catch.
    # This tells hypothesis: "If this data is bad, just discard it and try another."
    try:
        _validate_input(X, y)
    except ValueError:
        assume(False)  # Prunes this example from the test run

    # Now we can safely test the math against a reference implementation (scipy),
    # knowing the input is valid.
    params = linear_regression(X, y)
    lr_result = linregress(X.flatten(), y.flatten())

    assert np.allclose(params, [lr_result.intercept, lr_result.slope], rtol=1e-4, atol=1e-6)
