# Marketplace Demand Intelligence

An end-to-end data science project for marketplace demand analysis and forecasting using the public Olist Brazilian E-Commerce dataset.

**Project status:** Foundation / MVP in progress. This repository currently contains project scaffolding, data contracts, exploratory-analysis utilities, SQL analytics, baseline forecasting, and tests. No model performance or business-impact claims are made until experiments have been run on the downloaded data.

## Problem

Marketplace operators need to understand demand patterns across product categories and estimate near-term order volume. This project builds a reproducible workflow to:

1. Ingest and validate public marketplace order data.
2. Build a daily category-level demand series.
3. Explore seasonality, category mix, cancellations, and delivery outcomes.
4. Establish transparent forecasting baselines.
5. Evaluate models using chronological holdouts and forecast errors.
6. Translate results into clearly qualified operational insights.

## Dataset

**Brazilian E-Commerce Public Dataset by Olist** (Kaggle). The dataset contains multiple related CSV tables covering orders, order items, products, customers, payments, reviews, sellers, and geolocation.

Download the dataset from Kaggle and place the extracted CSV files in `data/raw/olist/`. Expected files are documented in [DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md).

Dataset access and licensing are governed by the original publisher and Kaggle listing. Review those terms before redistribution. The data is not included in this repository.

## Quick start

Python 3.10+ is recommended.

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Run tests:

```bash
pytest
```

Check whether the expected raw data files are present:

```bash
marketplace-data check-data
```

Build the cleaned daily category demand table:

```bash
marketplace-data build-demand
```

Outputs are written beneath `data/processed/` (ignored by Git).

## Initial analytical design

- **Demand definition:** count of order-item rows, grouped by purchase date and product category. This is a measurable proxy for units ordered, not a claim about fulfilled or unconstrained demand.
- **Category mapping:** product IDs are joined to the product category table. Missing categories are retained as `unknown`.
- **Date basis:** purchase timestamp, converted to calendar date.
- **Cancellation handling:** the initial demand target includes all observed purchased order items; cancellation sensitivity is a separate analysis rather than silently deleting records.
- **Evaluation:** chronological train/validation/test periods. No random row split for time-series forecasting.
- **Baselines:** seasonal-naive and moving-average forecasts before more complex models.
- **Metrics:** MAE, RMSE, and MAPE with explicit handling of zero actuals. WAPE may be reported for aggregate comparisons.

## Repository structure

```text
.
├── data/
│   ├── raw/                 # Downloaded source data (not committed)
│   └── processed/           # Generated datasets (not committed)
├── docs/
│   ├── DATA_DICTIONARY.md
│   └── EXPERIMENT_PLAN.md
├── notebooks/
│   └── 01_exploratory_analysis.ipynb
├── sql/
│   └── category_demand_analysis.sql
├── src/marketplace_demand/
│   ├── config.py
│   ├── data.py
│   ├── features.py
│   ├── metrics.py
│   └── baseline.py
├── tests/
├── .github/workflows/
└── pyproject.toml
```

## Roadmap

- [x] Define target, dataset contract, and reproducibility principles.
- [x] Add data validation and daily category aggregation pipeline.
- [x] Add SQL analytical queries and baseline forecast utilities.
- [x] Add unit tests and CI workflow.
- [ ] Download and inspect the source dataset; document actual row counts and date coverage.
- [ ] Complete EDA with charts and data-quality findings.
- [ ] Add chronological backtesting and benchmark results.
- [ ] Compare statistical and machine-learning models.
- [ ] Analyze category-level forecast errors and operational implications.
- [ ] Publish a results report with limitations and reproducible commands.

## Reproducibility and integrity

- Do not commit raw personal or source dataset files.
- Do not claim model accuracy until the experiment has been run.
- Keep a record of the data version, target definition, split dates, features, and model parameters.
- Fit preprocessing and feature transformations using training data only.
- Compare complex models against simple baselines.
- Distinguish association from causation; observational marketplace data cannot establish causal effects of promotions or operational changes on its own.

## Disclaimer

This is an educational portfolio project using historical public data. Forecasts are experimental and are not production inventory recommendations.
