"""Forecast evaluation metrics with explicit zero handling."""

from __future__ import annotations

import numpy as np


def _validate(actual, predicted) -> tuple[np.ndarray, np.ndarray]:
    y_true = np.asarray(actual, dtype=float)
    y_pred = np.asarray(predicted, dtype=float)
    if y_true.shape != y_pred.shape:
        raise ValueError("actual and predicted must have identical shapes")
    if y_true.size == 0:
        raise ValueError("metric inputs must not be empty")
    if not np.isfinite(y_true).all() or not np.isfinite(y_pred).all():
        raise ValueError("metric inputs must contain only finite values")
    return y_true, y_pred


def mae(actual, predicted) -> float:
    y_true, y_pred = _validate(actual, predicted)
    return float(np.mean(np.abs(y_true - y_pred)))


def rmse(actual, predicted) -> float:
    y_true, y_pred = _validate(actual, predicted)
    return float(np.sqrt(np.mean(np.square(y_true - y_pred))))


def mape(actual, predicted) -> float:
    """MAPE in percent, excluding zero actual observations.

    Returns NaN when all actual values are zero; always report the exclusion rule.
    """
    y_true, y_pred = _validate(actual, predicted)
    nonzero = y_true != 0
    if not nonzero.any():
        return float("nan")
    return float(np.mean(np.abs((y_true[nonzero] - y_pred[nonzero]) / y_true[nonzero])) * 100)


def wape(actual, predicted) -> float:
    """Weighted absolute percentage error in percent; undefined for zero total actual."""
    y_true, y_pred = _validate(actual, predicted)
    denominator = np.abs(y_true).sum()
    if denominator == 0:
        return float("nan")
    return float(np.abs(y_true - y_pred).sum() / denominator * 100)
