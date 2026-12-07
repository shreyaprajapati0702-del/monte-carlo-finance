import numpy as np
from typing import Optional


def generate_antithetic_normals(
    n_pairs: int,
    seed: Optional[int] = None,
):
    """Generate pairs of opposite standard normal shocks."""

    if n_pairs < 2:
        raise ValueError("At least two pairs are required")

    rng = np.random.default_rng(seed)

    z = rng.standard_normal(n_pairs)

    return z, -z


def monte_carlo_antithetic_price(
    S0: float,
    K: float,
    r: float,
    sigma: float,
    T: float,
    n_pairs: int = 100_000,
    q: float = 0.0,
    option_type: str = "call",
    seed: Optional[int] = None,
) -> dict:
    """
    Price a European option using antithetic variates.

    Returns price, standard error and 95% confidence interval.
    Total simulated paths = 2 * n_pairs.
    """

    if S0 <= 0 or K <= 0 or T <= 0:
        raise ValueError("S0, K and T must be positive")

    if sigma < 0:
        raise ValueError("Volatility cannot be negative")

    if n_pairs < 2:
        raise ValueError("At least two pairs are required")

    if option_type not in ("call", "put"):
        raise ValueError("Option type must be call or put")

    z_positive, z_negative = generate_antithetic_normals(
        n_pairs,
        seed
    )

    drift = (r - q - 0.5 * sigma**2) * T
    diffusion = sigma * np.sqrt(T)

    ST_positive = S0 * np.exp(
        drift + diffusion * z_positive
    )

    ST_negative = S0 * np.exp(
        drift + diffusion * z_negative
    )

    if option_type == "call":
        payoff_positive = np.maximum(ST_positive - K, 0)
        payoff_negative = np.maximum(ST_negative - K, 0)

    else:
        payoff_positive = np.maximum(K - ST_positive, 0)
        payoff_negative = np.maximum(K - ST_negative, 0)

    discount = np.exp(-r * T)

    paired_payoffs = discount * (
        payoff_positive + payoff_negative
    ) / 2

    price = paired_payoffs.mean()

    standard_error = (
        paired_payoffs.std(ddof=1) / np.sqrt(n_pairs)
    )

    return {
        "price": float(price),
        "standard_error": float(standard_error),
        "ci_95_lower": float(price - 1.96 * standard_error),
        "ci_95_upper": float(price + 1.96 * standard_error),
        "n_paths": 2 * n_pairs,
    }
