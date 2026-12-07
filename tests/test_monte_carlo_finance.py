import numpy as np
import pytest

from monte_carlo_finance.simulation import (
    simulate_gbm_paths,
    simulate_gbm_terminal_prices,
)

from monte_carlo_finance.option_pricing import (
    monte_carlo_european_price,
    black_scholes_price,
)

from monte_carlo_finance.analytics import (
    summarize_terminal_prices,
    calculate_var_cvar,
)

from monte_carlo_finance.variance_reduction import (
    generate_antithetic_normals,
    monte_carlo_antithetic_price,
)


def test_gbm_shape_and_initial_price():
    paths = simulate_gbm_paths(100, 0.08, 0.25, 1, 252, 1000, seed=42)

    assert paths.shape == (253, 1000)
    assert np.all(paths[0] == 100)
    assert np.all(paths > 0)


def test_gbm_reproducibility():
    a = simulate_gbm_paths(100, 0.08, 0.25, 1, 252, 100, seed=42)
    b = simulate_gbm_paths(100, 0.08, 0.25, 1, 252, 100, seed=42)

    np.testing.assert_array_equal(a, b)


def test_terminal_prices():
    prices = simulate_gbm_terminal_prices(100, 0.08, 0.25, 1, 1000, seed=42)

    assert prices.shape == (1000,)
    assert np.all(prices > 0)


def test_invalid_gbm_parameters():
    with pytest.raises(ValueError):
        simulate_gbm_paths(-100, 0.08, 0.25, 1, 252, 100)


def test_black_scholes_put_call_parity():
    call = black_scholes_price(100, 100, 0.04, 0.25, 1)
    put = black_scholes_price(100, 100, 0.04, 0.25, 1, option_type="put")

    expected = 100 - 100 * np.exp(-0.04)

    assert call - put == pytest.approx(expected)


def test_monte_carlo_price_close_to_black_scholes():
    mc = monte_carlo_european_price(
        100, 100, 0.04, 0.25, 1,
        n_paths=200_000,
        seed=42
    )

    bs = black_scholes_price(100, 100, 0.04, 0.25, 1)

    assert abs(mc["price"] - bs) < 4 * mc["standard_error"]


def test_option_invalid_type():
    with pytest.raises(ValueError):
        monte_carlo_european_price(
            100, 100, 0.04, 0.25, 1,
            option_type="invalid"
        )


def test_terminal_analytics():
    result = summarize_terminal_prices(
        [80, 100, 120, 140],
        initial_price=100
    )

    assert result["mean"] == pytest.approx(110)
    assert result["median"] == pytest.approx(110)


def test_var_cvar():
    result = calculate_var_cvar(
        [-0.01, -0.02, -0.05, 0.01, 0.02],
        confidence_level=0.80
    )

    assert result["CVaR"] >= result["VaR"]


def test_antithetic_normals():
    positive, negative = generate_antithetic_normals(1000, seed=42)

    np.testing.assert_array_equal(positive, -negative)


def test_antithetic_price_close_to_black_scholes():
    mc = monte_carlo_antithetic_price(
        100, 100, 0.04, 0.25, 1,
        n_pairs=100_000,
        option_type="call",
        seed=42
    )

    bs = black_scholes_price(100, 100, 0.04, 0.25, 1)

    assert abs(mc["price"] - bs) < 4 * mc["standard_error"]
