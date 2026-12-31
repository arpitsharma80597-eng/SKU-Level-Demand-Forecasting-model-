# SKU-Level Demand Forecasting Model

A reproducible end-to-end analytics project that forecasts next-week demand at SKU level. The repository demonstrates data preparation, SQL analysis, exploratory data analysis, a moving-average baseline, time-based backtesting, model evaluation and business reporting.

## Business problem
Retail planners need an estimate of how many units of each product may sell next week. SKU-level forecasts can support replenishment discussions and help teams identify products that need closer review.

## Workflow
1. Generate reproducible synthetic daily sales for 12 SKUs.
2. Validate and clean dates, SKU identifiers and sales quantities.
3. Aggregate daily sales into 40 complete Monday-to-Sunday weeks.
4. Explore historical demand in a Jupyter notebook.
5. Forecast each SKU using the latest four observed weeks.
6. Backtest on the final four weeks without using future observations.
7. Evaluate with MAE, RMSE and WAPE, overall and by SKU.
8. Export forecast outputs, quality checks and business reports.

## Repository structure

```text
.
├── .github/workflows/       # Automated test workflow
├── config/                  # Forecast settings
├── data/                    # Synthetic input and generated outputs
├── docs/                    # Methodology, data dictionary and decision memo
├── notebooks/               # Exploratory data analysis
├── reports/                 # Executive summary, metrics and SVG charts
├── sql/                     # PostgreSQL schema and analysis queries
├── src/                     # Modular Python source code
├── tests/                   # Unit tests
├── AI_LOG.md                # AI assistance and human review checklist
├── CONTRIBUTING.md
├── requirements.txt
└── README.md
```

## Setup and run

Use Python 3.9 or later. Run these commands from the repository root:

```bash
pip install -r requirements.txt
python src/run_pipeline.py
pytest -q
```

The pipeline creates:
- `data/raw_sales.csv`
- `data/weekly_demand.csv`
- `data/backtest_results.csv`
- `data/model_metrics.csv`
- `data/sku_metrics.csv`
- `data/sku_demand_summary.csv`
- `data/forecast_next_week.csv`
- `data/data_quality_report.csv`

The current generated CSV snapshots are committed as examples. Run the pipeline again to reproduce them.

## Exploratory analysis

Open `notebooks/01_demand_exploration.ipynb` in Jupyter or VS Code after running the pipeline. It reviews dataset coverage, SKU demand summaries, weekly demand trends and backtest outputs.

## SQL analysis

The SQL folder contains a PostgreSQL table definition and queries for weekly demand, SKU summaries, data-quality checks and total weekly trends. Import `data/raw_sales.csv` into the `sales` table first. The SQL schema uses the same `sale_date`, `sku` and `units_sold` fields as the CSV.

## Forecast method

The baseline forecast for each SKU is the average of its latest four observed weekly demand values. The final four weeks are evaluated one at a time; each forecast only uses earlier weeks.

- **MAE:** average absolute error, measured in units.
- **RMSE:** square root of average squared error; larger misses receive more weight.
- **WAPE:** total absolute error divided by total actual demand.

See `docs/methodology.md`, `docs/data_dictionary.md` and `reports/model_performance.md` for details.

## Reports

- `reports/executive_summary.md` provides the business summary and sample metrics.
- `reports/model_performance.md` explains the backtest design and metrics.
- `reports/weekly_demand_trend.svg` visualizes total weekly sample demand.
- `reports/top_sku_demand.svg` compares total demand by SKU.

## Assumptions and limitations

All data in this project is synthetic demonstration data, not real business data. The baseline does not explicitly model promotions, prices, holidays, stock-outs, returns, lead times or product lifecycle. Do not use these sample forecasts as automated purchasing instructions. A production solution would need verified business data, stronger benchmarks and ongoing error monitoring.

## AI usage

AI assistance is documented in `AI_LOG.md`. Before submission, run the project, run the tests, inspect the notebook and make sure you can explain the approach and limitations.
