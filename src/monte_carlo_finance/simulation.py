import numpy as np
from typing import Optional


def simulate_gbm_paths(
    initial_price: float,
    annual_drift: float,
    annual_volatility: float,
    years: float,
    steps: int,
    n_paths: int,
    seed: Optional[int] = None,
) -> np.ndarray:
    """
    Simulate stock-price paths using Geometric Brownian Motion.

    Returns an array with shape (steps + 1, n_paths).
    """

    if initial_price <= 0:
        raise ValueError("Initial price must be positive")

    if annual_volatility < 0:
        raise ValueError("Volatility cannot be negative")

    if years <= 0 or steps <= 0 or n_paths <= 0:
        raise ValueError("Time, steps and paths must be positive")

    dt = years / steps

    rng = np.random.default_rng(seed)

    Z = rng.standard_normal((steps, n_paths))

    increments = (
        (annual_drift - 0.5 * annual_volatility**2) * dt
        + annual_volatility * np.sqrt(dt) * Z
    )

    log_paths = np.vstack([
        np.zeros(n_paths),
        np.cumsum(increments, axis=0)
    ])

    price_paths = initial_price * np.exp(log_paths)

    return price_paths


def simulate_gbm_terminal_prices(
    initial_price: float,
    annual_drift: float,
    annual_volatility: float,
    years: float,
    n_paths: int,
    seed: Optional[int] = None,
) -> np.ndarray:
    """Simulate terminal prices without storing intermediate paths."""

    return simulate_gbm_paths(
        initial_price=initial_price,
        annual_drift=annual_drift,
        annual_volatility=annual_volatility,
        years=years,
        steps=1,
        n_paths=n_paths,
        seed=seed,
    )[-1]

