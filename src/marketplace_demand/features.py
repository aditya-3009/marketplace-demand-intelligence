"""Leakage-conscious time-series split and feature helpers."""

from __future__ import annotations

import pandas as pd


def chronological_split(
    frame: pd.DataFrame,
    *,
    date_column: str = "date",
    train_fraction: float = 0.70,
    validation_fraction: float = 0.15,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split unique dates in chronological order into train/validation/test."""
    if not 0 < train_fraction < 1:
        raise ValueError("train_fraction must be between 0 and 1")
    if not 0 < validation_fraction < 1:
        raise ValueError("validation_fraction must be between 0 and 1")
    if train_fraction + validation_fraction >= 1:
        raise ValueError("train_fraction + validation_fraction must be less than 1")
    if date_column not in frame.columns:
        raise KeyError(f"Missing date column: {date_column}")

    dates = pd.Index(pd.to_datetime(frame[date_column]).dropna().sort_values().unique())
    if len(dates) < 3:
        raise ValueError("At least three unique dates are required for a chronological split")

    train_end = max(1, int(len(dates) * train_fraction))
    validation_end = max(train_end + 1, int(len(dates) * (train_fraction + validation_fraction)))
    validation_end = min(validation_end, len(dates) - 1)

    train_dates = set(dates[:train_end])
    validation_dates = set(dates[train_end:validation_end])
    test_dates = set(dates[validation_end:])

    parsed = pd.to_datetime(frame[date_column])
    return (
        frame.loc[parsed.isin(train_dates)].copy(),
        frame.loc[parsed.isin(validation_dates)].copy(),
        frame.loc[parsed.isin(test_dates)].copy(),
    )


def add_calendar_features(frame: pd.DataFrame, date_column: str = "date") -> pd.DataFrame:
    """Add deterministic calendar features; does not fit on future observations."""
    result = frame.copy()
    dates = pd.to_datetime(result[date_column])
    result["day_of_week"] = dates.dt.dayofweek
    result["day_of_month"] = dates.dt.day
    result["month"] = dates.dt.month
    result["quarter"] = dates.dt.quarter
    result["is_weekend"] = dates.dt.dayofweek.isin([5, 6]).astype("int8")
    return result
