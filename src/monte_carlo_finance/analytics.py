import numpy as np


def summarize_terminal_prices(
    terminal_prices,
    initial_price,
    lower_thresholds=(90.0, 80.0),
    upper_threshold=120.0,
):
    """Calculate summary statistics and terminal-price probabilities."""

    prices = np.asarray(terminal_prices, dtype=float).ravel()

    if prices.size == 0:
        raise ValueError("Terminal prices cannot be empty")

    if not np.isfinite(prices).all():
        raise ValueError("Prices must be finite")

    if (prices < 0).any():
        raise ValueError("Prices cannot be negative")

    if initial_price <= 0:
        raise ValueError("Initial price must be positive")

    summary = {
        "mean": float(np.mean(prices)),
        "median": float(np.median(prices)),
        "percentile_5": float(np.percentile(prices, 5)),
        "percentile_95": float(np.percentile(prices, 95)),
        "probability_loss": float(np.mean(prices < initial_price)),
    }

    for threshold in lower_thresholds:
        summary[f"prob_below_{threshold:g}"] = float(
            np.mean(prices < threshold)
        )

    if upper_threshold is not None:
        summary[f"prob_above_{upper_threshold:g}"] = float(
            np.mean(prices > upper_threshold)
        )

    return summary


def calculate_var_cvar(
    returns,
    confidence_level=0.95,
):
    """
    Calculate historical Value at Risk and Conditional VaR.

    Returns positive loss magnitudes, not negative returns.
    """

    returns = np.asarray(returns, dtype=float).ravel()

    if returns.size == 0:
        raise ValueError("Returns cannot be empty")

    if not np.isfinite(returns).all():
        raise ValueError("Returns must be finite")

    if not 0 < confidence_level < 1:
        raise ValueError("Confidence level must be between 0 and 1")

    losses = -returns

    var = np.quantile(losses, confidence_level)

    tail_losses = losses[losses >= var]

    cvar = tail_losses.mean()

    return {
        "VaR": float(var),
        "CVaR": float(cvar),
        "Confidence Level": confidence_level,
    }
