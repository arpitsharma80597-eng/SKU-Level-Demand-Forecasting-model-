# SKU-Level Demand Forecasting Model

A reproducible analytics project that estimates next-week demand for individual SKUs. It demonstrates data preparation, weekly aggregation, exploratory analysis, a moving-average baseline, time-based backtesting and business interpretation.

## Business problem
Retail planners need a practical estimate of how many units each product may sell next week. SKU-level forecasts can support replenishment conversations and help identify products that may need closer attention.

## Project workflow
1. Generate a reproducible synthetic daily sales dataset for 12 SKUs.
2. Validate and clean dates, SKU identifiers and unit values.
3. Aggregate daily sales into Monday-to-Sunday weekly demand.
4. Explore demand patterns in a Jupyter notebook.
5. Forecast each SKU using its latest four completed weeks.
6. Backtest on the final four observed weeks without using future data.
7. Evaluate results with MAE, RMSE and WAPE.
8. Create next-week SKU forecasts and review the business limitations.

## Repository structure

```text
.
├── config/
│   └── forecast_config.json
├── data/
│   └── README.md
├── docs/
│   ├── data_dictionary.md
│   ├── decision_memo.md
│   └── methodology.md
├── notebooks/
│   └── 01_demand_exploration.ipynb
├── reports/
│   └── README.md
├── sql/
│   ├── 01_weekly_demand.sql
│   ├── 02_sku_summary.sql
│   └── 03_data_quality_checks.sql
├── src/
│   └── run_pipeline.py
├── tests/
│   └── test_pipeline.py
├── AI_LOG.md
├── requirements.txt
└── README.md
```

## Setup and run

Use Python 3.9 or later. From the repository root:

```bash
pip install -r requirements.txt
python src/run_pipeline.py
```

The pipeline creates these files inside `data/`:
- `raw_sales.csv` — synthetic daily sales.
- `weekly_demand.csv` — weekly demand by SKU.
- `backtest_results.csv` — held-out actuals and predictions.
- `model_metrics.csv` — MAE, RMSE and WAPE.
- `forecast_next_week.csv` — next-week forecast by SKU.

## Exploratory analysis

After running the pipeline, open `notebooks/01_demand_exploration.ipynb` in Jupyter Notebook or VS Code and run the cells from top to bottom.

## Testing

Install pytest if it is not already available, then run:

```bash
pytest -q
```

## Forecast method and evaluation

The baseline forecast is the mean of the latest four observed weekly demand values for each SKU. Backtesting evaluates the final four weeks one at a time, using only earlier weeks as training history.

- **MAE:** average absolute error, in units.
- **RMSE:** square root of mean squared error; it penalizes larger misses more strongly.
- **WAPE:** sum of absolute errors divided by total actual demand.

See `docs/methodology.md` and `docs/data_dictionary.md` for more detail.

## Assumptions and limitations

All sample sales data is synthetic and generated with a fixed random seed. The baseline does not explicitly model promotions, prices, holidays, stock-outs, returns or product lifecycle. It is an educational planning baseline, not a production purchasing recommendation. A real deployment would require validated company data, additional benchmark models and ongoing monitoring.

## AI usage

AI assistance is documented in `AI_LOG.md`. The project owner should review the generated code, run the workflow and be able to explain the assumptions and results before submission.
