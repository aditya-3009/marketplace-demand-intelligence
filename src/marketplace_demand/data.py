"""Input validation and construction of daily category demand."""

from __future__ import annotations

from pathlib import Path
import pandas as pd

from .config import EXPECTED_FILES, RAW_DIR


class DataValidationError(ValueError):
    """Raised when source data does not meet the expected contract."""


REQUIRED_COLUMNS = {
    "orders": {"order_id", "order_purchase_timestamp", "order_status"},
    "order_items": {"order_id", "order_item_id", "product_id"},
    "products": {"product_id", "product_category_name"},
}


def load_source_tables(raw_dir: Path = RAW_DIR) -> dict[str, pd.DataFrame]:
    """Load required Olist CSV files, raising a clear error when any are absent."""
    missing = [filename for filename in EXPECTED_FILES.values() if not (raw_dir / filename).is_file()]
    if missing:
        raise FileNotFoundError(
            f"Missing source files in {raw_dir}: {', '.join(missing)}. "
            "Download and extract the Olist dataset as described in README.md."
        )

    tables = {
        key: pd.read_csv(raw_dir / filename)
        for key, filename in EXPECTED_FILES.items()
    }
    validate_source_tables(tables)
    return tables


def validate_source_tables(tables: dict[str, pd.DataFrame]) -> None:
    """Validate required tables and columns before joining."""
    for table_name, required in REQUIRED_COLUMNS.items():
        if table_name not in tables:
            raise DataValidationError(f"Required table is absent: {table_name}")
        missing = required.difference(tables[table_name].columns)
        if missing:
            raise DataValidationError(
                f"Table '{table_name}' is missing required columns: {sorted(missing)}"
            )


def build_daily_category_demand(
    tables: dict[str, pd.DataFrame],
    *,
    include_statuses: set[str] | None = None,
) -> pd.DataFrame:
    """Aggregate purchased order items by purchase date and product category.

    The default target includes every order status to preserve observed purchase
    activity. Pass include_statuses for a sensitivity analysis; do not interpret
    a filtered target as unconstrained demand without additional justification.
    """
    validate_source_tables(tables)

    orders = tables["orders"].copy()
    items = tables["order_items"].copy()
    products = tables["products"].copy()

    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"], errors="coerce", utc=True
    )
    orders = orders.dropna(subset=["order_purchase_timestamp", "order_id"])
    if include_statuses is not None:
        orders = orders[orders["order_status"].isin(include_statuses)]

    items = items.dropna(subset=["order_id", "product_id"])
    products = products.drop_duplicates(subset=["product_id"], keep="first")

    merged = items.merge(
        orders[["order_id", "order_purchase_timestamp", "order_status"]],
        on="order_id",
        how="inner",
        validate="many_to_one",
    ).merge(
        products[["product_id", "product_category_name"]],
        on="product_id",
        how="left",
        validate="many_to_one",
    )

    merged["category"] = merged["product_category_name"].fillna("unknown")
    merged["date"] = merged["order_purchase_timestamp"].dt.tz_convert(None).dt.normalize()

    daily = (
        merged.groupby(["date", "category"], as_index=False)
        .agg(
            demand_units=("order_item_id", "count"),
            unique_orders=("order_id", "nunique"),
        )
        .sort_values(["date", "category"])
        .reset_index(drop=True)
    )
    daily["demand_units"] = daily["demand_units"].astype("int64")
    daily["unique_orders"] = daily["unique_orders"].astype("int64")
    return daily


def save_daily_demand(daily: pd.DataFrame, output_path: Path) -> None:
    """Persist the aggregated demand table as CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    daily.to_csv(output_path, index=False)


def save_daily_demand(daily: pd.DataFrame, output_path: Path) -> None:
    """Persist the aggregated demand table as CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    daily.to_csv(output_path, index=False)
