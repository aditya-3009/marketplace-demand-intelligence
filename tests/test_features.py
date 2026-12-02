import pandas as pd
import pytest

from marketplace_demand.features import add_calendar_features, chronological_split


def test_chronological_split_has_no_date_overlap():
    frame = pd.DataFrame({"date": pd.date_range("2024-01-01", periods=20), "value": range(20)})
    train, validation, test = chronological_split(frame)
    assert train["date"].max() < validation["date"].min()
    assert validation["date"].max() < test["date"].min()


def test_calendar_features():
    frame = pd.DataFrame({"date": pd.to_datetime(["2024-01-06", "2024-01-08"])})
    result = add_calendar_features(frame)
    assert result["is_weekend"].tolist() == [1, 0]
    assert result["day_of_week"].tolist() == [5, 0]


def test_invalid_split_fractions_fail():
    frame = pd.DataFrame({"date": pd.date_range("2024-01-01", periods=10)})
    with pytest.raises(ValueError):
        chronological_split(frame, train_fraction=0.8, validation_fraction=0.3)
