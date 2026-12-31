# Model performance report

## Backtesting design
The most recent four weeks are evaluated one at a time. For each test week, the forecast uses only the four latest weekly observations before that week. This preserves chronological order and prevents future observations from entering the historical forecast.

## Overall results

| Metric | Result | Meaning |
|---|---:|---|
| MAE | 2.30 units | Average absolute error per SKU-week |
| RMSE | 2.73 units | Gives larger misses more weight |
| WAPE | 1.43% | Total absolute error divided by total actual demand |

There are 48 SKU-week observations in the evaluation window.

## SKU-level review
See `data/sku_metrics.csv` for MAE and WAPE for each product. Reviewing SKU-level error is important because an overall metric can hide products that are harder to forecast.

## Interpretation
These metrics are generated from synthetic demonstration data. They should not be described as the accuracy of a live retail forecasting system.

## Suggested next steps
1. Compare the moving average with a seasonal-naive benchmark.
2. Add promotion, price and holiday information when reliable data is available.
3. Account for stock-outs and returns so sales are not mistaken for unconstrained demand.
4. Monitor forecast errors after each new week of actuals.
