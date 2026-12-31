# Generated data

This folder receives the sample input and output CSV files when the pipeline runs.

From the repository root:

```bash
pip install -r requirements.txt
python src/run_pipeline.py
```

The pipeline creates raw_sales.csv, weekly_demand.csv, backtest_results.csv, model_metrics.csv and forecast_next_week.csv. These are reproducible synthetic demonstration data, not actual business records.
