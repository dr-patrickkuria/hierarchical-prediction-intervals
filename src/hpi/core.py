"""Prediction intervals for a regional total built from many related sites."""
import numpy as np


def simulate_network(rng, weeks=168, sites=40, shared=0.7, phi=0.5):
    """Weekly demand whose shocks are partly shared by every site."""
    t = np.arange(weeks)
    base = rng.uniform(50, 150, sites)
    season = 0.15 * np.sin(2 * np.pi * t[:, None] / 52 + rng.uniform(0, 0.6, sites))
    common, local = np.zeros(weeks), np.zeros((weeks, sites))
    for i in range(1, weeks):
        common[i] = phi * common[i - 1] + rng.normal(0, 0.06)
        local[i] = phi * local[i - 1] + rng.normal(0, 0.06, sites)
    shock = np.sqrt(shared) * common[:, None] + np.sqrt(1 - shared) * local
    return base * (1 + season + 0.001 * t[:, None] + shock)


def design(t):
    a = 2 * np.pi * t / 52
    return np.column_stack([np.ones_like(a), t, np.sin(a), np.cos(a)])


def fit_forecast(history, horizon):
    """Trend and seasonal regression per site. Returns forecasts and residuals."""
    n = len(history)
    X = design(np.arange(n, dtype=float))
    beta, *_ = np.linalg.lstsq(X, history, rcond=None)
    residuals = (history - X @ beta) * np.sqrt(n / (n - X.shape[1]))
    return design(np.arange(n, n + horizon, dtype=float)) @ beta, residuals


def block_index(rng, n, horizon, draws, block):
    """Row numbers made of consecutive blocks, so persistence survives resampling."""
    count = -(-horizon // block)
    starts = rng.integers(0, n - block + 1, (draws, count))
    return (starts[:, :, None] + np.arange(block)).reshape(draws, -1)[:, :horizon]


def regional_interval(forecast, residuals, rng, method="joint", level=0.9, draws=400, block=6):
    """Interval for the sum over sites, for each week of the horizon.

    joint: the same weeks are drawn for every site, keeping sites in step.
    independent: each site gets its own weeks, which breaks that link.
    sum_of_limits: adds up the separate limits of every site.
    """
    horizon, sites = forecast.shape
    n = len(residuals)
    tails = [(1 - level) / 2, (1 + level) / 2]
    if method == "joint":
        idx = block_index(rng, n, horizon, draws, block)
        errors = residuals.sum(axis=1)[idx]
    elif method in ("independent", "sum_of_limits"):
        paths = np.stack([residuals[block_index(rng, n, horizon, draws, block), s]
                          for s in range(sites)], axis=2)
        if method == "sum_of_limits":
            return (forecast + np.quantile(paths, tails, axis=0)).sum(axis=2)
        errors = paths.sum(axis=2)
    else:
        raise ValueError(f"unknown method: {method}")
    return forecast.sum(axis=1) + np.quantile(errors, tails, axis=0)


def experiment(networks=200, horizon=12, seed=7):
    rng = np.random.default_rng(seed)
    methods = ("sum_of_limits", "independent", "joint")
    hits, widths = {m: [] for m in methods}, {m: [] for m in methods}
    for _ in range(networks):
        y = simulate_network(rng)
        forecast, residuals = fit_forecast(y[:-horizon], horizon)
        actual = y[-horizon:].sum(axis=1)
        for m in methods:
            low, high = regional_interval(forecast, residuals, rng, m)
            hits[m].append((actual >= low) & (actual <= high))
            widths[m].append((high - low) / actual)
    return {m: {"coverage": round(float(np.mean(hits[m])), 3),
                "relative_width": round(float(np.mean(widths[m])), 3)} for m in methods}
