import numpy as np
from scipy.stats import norm
from typing import Optional

def monte_carlo_european_price(
    S0: float,
    K: float,
    r: float,
    sigma: float,
    T: float,
    n_paths: int = 100_000,
    q: float = 0.0,
    option_type: str = "call",
    seed: Optional[int] = None,
) -> dict:
    """
    Price a European call or put using risk-neutral Monte Carlo simulation.

    Returns the estimated price, standard error and 95% confidence interval.
    """

    if S0 <= 0 or K <= 0 or T <= 0:
        raise ValueError("S0, K and T must be positive")

    if sigma < 0:
        raise ValueError("Volatility cannot be negative")

    if n_paths < 2:
        raise ValueError("At least two paths are required")

    if option_type not in ("call", "put"):
        raise ValueError("Option type must be 'call' or 'put'")

    rng = np.random.default_rng(seed)

    Z = rng.standard_normal(n_paths)

    # Risk-neutral terminal stock prices
    ST = S0 * np.exp(
        (r - q - 0.5 * sigma**2) * T
        + sigma * np.sqrt(T) * Z
    )

    # Option payoff
    if option_type == "call":
        payoff = np.maximum(ST - K, 0)
    else:
        payoff = np.maximum(K - ST, 0)

    # Discount to present value
    discounted_payoff = np.exp(-r * T) * payoff

    price = discounted_payoff.mean()

    standard_error = (
        discounted_payoff.std(ddof=1) / np.sqrt(n_paths)
    )

    return {
        "price": price,
        "standard_error": standard_error,
        "ci_95_lower": price - 1.96 * standard_error,
        "ci_95_upper": price + 1.96 * standard_error,
    }


def black_scholes_price(
    S0: float,
    K: float,
    r: float,
    sigma: float,
    T: float,
    q: float = 0.0,
    option_type: str = "call",
) -> float:
    """Calculate the analytical Black-Scholes European option price."""

    if S0 <= 0 or K <= 0 or T <= 0:
        raise ValueError("S0, K and T must be positive")

    if sigma < 0:
        raise ValueError("Volatility cannot be negative")

    if option_type not in ("call", "put"):
        raise ValueError("Option type must be 'call' or 'put'")

    # Handle zero volatility separately
    if sigma == 0:
        forward_price = S0 * np.exp((r - q) * T)

        if option_type == "call":
            payoff = max(forward_price - K, 0)
        else:
            payoff = max(K - forward_price, 0)

        return np.exp(-r * T) * payoff

    d1 = (
        np.log(S0 / K)
        + (r - q + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        return (
            S0 * np.exp(-q * T) * norm.cdf(d1)
            - K * np.exp(-r * T) * norm.cdf(d2)
        )

    return (
        K * np.exp(-r * T) * norm.cdf(-d2)
        - S0 * np.exp(-q * T) * norm.cdf(-d1)
    )
