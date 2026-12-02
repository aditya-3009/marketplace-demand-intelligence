"""Simple, transparent forecasting baselines."""

from __future__ import annotations

import pandas as pd


def seasonal_naive(
    train: pd.Series,
    forecast_index: pd.Index,
    *,
    season_length: int = 7,
) -> pd.Series:
    """Repeat the last observed seasonal cycle over the forecast horizon."""
    if season_length < 1:
        raise ValueError("season_length must be positive")
    if len(train) < season_length:
        raise ValueError("training series must contain at least one full seasonal cycle")
    last_cycle = train.iloc[-season_length:].to_numpy()
    values = [last_cycle[i % season_length] for i in range(len(forecast_index))]
    return pd.Series(values, index=forecast_index, name="prediction", dtype=float)


def moving_average(
    train: pd.Series,
    forecast_index: pd.Index,
    *,
    window: int = 7,
) -> pd.Series:
    """Forecast each future period with the mean of the last observed window."""
    if window < 1:
        raise ValueError("window must be positive")
    if len(train) < window:
        raise ValueError("training series is shorter than the requested window")
    value = float(train.iloc[-window:].mean())
    return pd.Series(value, index=forecast_index, name="prediction", dtype=float)
