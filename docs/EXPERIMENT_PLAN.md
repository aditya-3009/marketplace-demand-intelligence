# Experiment plan

## Research questions

1. How concentrated is observed order-item demand across product categories?
2. How do daily and weekly demand patterns vary by category?
3. How much do simple seasonal baselines explain compared with more complex models?
4. Which categories have the highest absolute and relative forecast errors?
5. How sensitive are conclusions to canceled orders and sparse categories?

## Target and unit of analysis

Initial target: count of order-item rows per purchase date and product category. The unit of analysis is category-day. A complete date spine should be created for selected category windows before evaluating forecasts so that zero-demand dates are represented consistently.

## Validation protocol

- Sort observations by purchase date.
- Reserve the latest chronological block as a final test set.
- Use an earlier chronological validation block for model selection.
- Fit imputation, scaling, feature selection, and model parameters on training data only.
- For multi-step forecasts, ensure features do not use future observations.
- Compare against at least a seasonal-naive baseline and a moving-average baseline.
- Report split boundaries, horizon, number of evaluated observations, and category coverage.

## Candidate models

1. Seasonal naive (7-day cycle).
2. Rolling or expanding moving average.
3. ARIMA/SARIMA for sufficiently long, stable category series.
4. Random Forest with calendar and lag features.
5. Gradient-boosted trees (for example, XGBoost) if justified by validation results.

## Metrics

- MAE: interpretable absolute error in item-count units.
- RMSE: penalizes large misses more heavily.
- MAPE: report only with the zero-actual exclusion rule and the number of excluded observations.
- WAPE: aggregate absolute error divided by aggregate actual volume; undefined when total actual volume is zero.

Report both aggregate and category-level metrics. Do not compare percentage metrics across sparse series without explaining denominator effects.

## Required diagnostics

- Residuals over time.
- Error by forecast horizon.
- Error by category volume tier.
- Performance against naive baselines.
- Sensitivity to cancellation-status filtering.
- Missing dates and sparse category handling.

## Reporting standard

Every reported result must include the experiment configuration and the exact dataset/split used. Keep raw predictions and metric outputs so the report can be regenerated. No performance result is assumed in advance.
