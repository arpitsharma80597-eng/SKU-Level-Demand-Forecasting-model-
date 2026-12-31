# SKU-Level Demand Forecasting Model

A beginner-friendly analytics project that forecasts weekly product demand at SKU level. It uses Python, pandas and SQL to prepare sales data, create a simple baseline forecast, and evaluate it with a time-based backtest.

## Business problem
A retail team needs an estimate of how many units each SKU may sell next week. Better estimates can support replenishment planning and reduce avoidable stock-outs or excess inventory.

## Project workflow
1. Generate a reproducible sample sales dataset.
2. Clean the data and aggregate daily sales into weekly SKU demand.
3. Create a 4-week moving-average forecast for each SKU.
4. Backtest the forecast using the last 4 weeks of available history.
5. Save forecast and evaluation outputs for review.

## Run the project
Use Python 3.9+.

```bash
pip install -r requirements.txt
python src/run_pipeline.py
```

The script creates files in the `data/` folder. All sample data is synthetic and is only intended for demonstrating the workflow.

## Main outputs
- `data/weekly_demand.csv`: weekly units sold by SKU.
- `data/forecast_next_week.csv`: next-week forecast by SKU.
- `data/backtest_results.csv`: actual vs forecast for the backtest period.
- `data/model_metrics.csv`: MAE, RMSE and WAPE summary.

## Forecast method
The baseline forecast is the average weekly demand over the latest four observed weeks. It is intentionally kept simple so that the result is explainable and can be compared with more advanced models later.

## Limitations and next steps
The dataset is synthetic. The baseline does not include price, promotions, holidays, stock-outs or seasonality. A production version should use validated sales and inventory data, compare multiple models, and monitor forecast error over time.

## Project structure
```
.
├── data/                 # Generated data and outputs
├── sql/                  # SQL analysis queries
├── src/
│   └── run_pipeline.py   # End-to-end Python workflow
├── AI_LOG.md             # Record of AI assistance and review
└── requirements.txt
```
