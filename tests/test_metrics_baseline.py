import numpy as np
import pandas as pd
import pytest

from marketplace_demand.baseline import moving_average, seasonal_naive
from marketplace_demand.metrics import mae, mape, rmse, wape


def test_metrics_known_values():
    actual = [1, 2, 3]
    predicted = [2, 2, 5]
    assert mae(actual, predicted) == pytest.approx(1.0)
    assert rmse(actual, predicted) == pytest.approx(np.sqrt(5 / 3))
    assert mape(actual, predicted) == pytest.approx((100 + 0 + 200 / 3) / 3)
    assert wape(actual, predicted) == pytest.approx(100 / 6 * 100)


def test_percentage_metrics_handle_zero_actuals():
    assert np.isnan(mape([0, 0], [1, 2]))
    assert np.isnan(wape([0, 0], [1, 2]))


def test_seasonal_naive_repeats_last_cycle():
    train = pd.Series([1, 2, 3, 4, 5, 6, 7])
    forecast = seasonal_naive(train, pd.RangeIndex(4), season_length=7)
    assert forecast.tolist() == [1, 2, 3, 4]


def test_moving_average_is_constant_over_horizon():
    train = pd.Series([1, 2, 3, 4, 5, 6, 7])
    forecast = moving_average(train, pd.RangeIndex(3), window=7)
    assert forecast.tolist() == [4.0, 4.0, 4.0]


def test_short_training_series_fails():
    with pytest.raises(ValueError):
        seasonal_naive(pd.Series([1, 2]), pd.RangeIndex(1), season_length=7)
