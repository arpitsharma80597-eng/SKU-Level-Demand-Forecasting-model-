# Reports and outputs

Run `python src/run_pipeline.py` from the repository root to generate the CSV outputs in `data/`.

Review the following in order:
1. `weekly_demand.csv` to understand the weekly demand profile.
2. `backtest_results.csv` to compare predictions with held-out actual demand.
3. `model_metrics.csv` for overall MAE, RMSE and WAPE.
4. `forecast_next_week.csv` for the next-week SKU estimates.

The report values are generated from synthetic data. Do not present them as actual company performance.
