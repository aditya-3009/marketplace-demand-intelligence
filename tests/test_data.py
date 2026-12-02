import pandas as pd
import pytest

from marketplace_demand.data import (
    DataValidationError,
    build_daily_category_demand,
    validate_source_tables,
)


def sample_tables():
    return {
        "orders": pd.DataFrame({
            "order_id": ["a", "b", "c"],
            "order_purchase_timestamp": [
                "2018-01-01T10:00:00Z",
                "2018-01-01T11:00:00Z",
                "2018-01-02T10:00:00Z",
            ],
            "order_status": ["delivered", "canceled", "delivered"],
        }),
        "order_items": pd.DataFrame({
            "order_id": ["a", "a", "b", "c"],
            "order_item_id": [1, 2, 1, 1],
            "product_id": ["p1", "p1", "p2", "p3"],
        }),
        "products": pd.DataFrame({
            "product_id": ["p1", "p2"],
            "product_category_name": ["home", "books"],
        }),
    }


def test_build_daily_category_demand_counts_items_and_orders():
    result = build_daily_category_demand(sample_tables())
    home = result[result["category"] == "home"].iloc[0]
    assert home["demand_units"] == 2
    assert home["unique_orders"] == 1
    unknown = result[result["category"] == "unknown"].iloc[0]
    assert unknown["demand_units"] == 1


def test_status_filter_is_explicit():
    result = build_daily_category_demand(sample_tables(), include_statuses={"delivered"})
    assert "books" not in set(result["category"])


def test_missing_required_column_fails_clearly():
    tables = sample_tables()
    tables["orders"] = tables["orders"].drop(columns=["order_status"])
    with pytest.raises(DataValidationError):
        validate_source_tables(tables)
