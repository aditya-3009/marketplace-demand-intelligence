"""Command-line entry points."""

from __future__ import annotations

import argparse

from .config import EXPECTED_FILES, PROCESSED_DIR, RAW_DIR
from .data import build_daily_category_demand, load_source_tables, save_daily_demand


def main() -> None:
    parser = argparse.ArgumentParser(prog="marketplace-data")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("check-data", help="Validate required raw source files and columns")
    subparsers.add_parser("build-demand", help="Create the daily category demand table")
    args = parser.parse_args()

    if args.command == "check-data":
        missing = [name for name in EXPECTED_FILES.values() if not (RAW_DIR / name).is_file()]
        if missing:
            parser.error(
                f"Missing files in {RAW_DIR}: {', '.join(missing)}. "
                "See README.md for setup instructions."
            )
        tables = load_source_tables()
        print("Source files found and required columns validated.")
        for name, table in tables.items():
            print(f"{name}: {len(table):,} rows")
    elif args.command == "build-demand":
        tables = load_source_tables()
        daily = build_daily_category_demand(tables)
        output = PROCESSED_DIR / "daily_category_demand.csv"
        save_daily_demand(daily, output)
        print(f"Saved {len(daily):,} daily-category rows to {output}")


if __name__ == "__main__":
    main()
