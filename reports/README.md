# Reports and visual outputs

The report snapshots are based on the synthetic dataset committed in `data/`.

- `executive_summary.md`: scope, sample metrics and business recommendation.
- `model_performance.md`: backtesting design and metric interpretation.
- `weekly_demand_trend.svg`: aggregate weekly demand across all SKUs.
- `top_sku_demand.svg`: total demand by SKU.

To regenerate the underlying CSV files, run `python src/run_pipeline.py` from the repository root. The SVG and Markdown report snapshots are illustrative committed outputs and can be refreshed after changing the dataset or model.
