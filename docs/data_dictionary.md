# Data dictionary

All generated data is synthetic.

| File | Field | Meaning |
|---|---|---|
| raw_sales.csv | date | Calendar date of the sample sale |
| raw_sales.csv | sku | Product identifier |
| raw_sales.csv | units_sold | Units sold on that date |
| weekly_demand.csv | week_start | Monday starting the reporting week |
| weekly_demand.csv | weekly_units | Total units sold for the SKU in that week |
| backtest_results.csv | actual_units | Observed units in a held-out week |
| backtest_results.csv | forecast_units | Forecast made using earlier weeks only |
| backtest_results.csv | absolute_error | Absolute difference between actual and forecast |
| model_metrics.csv | metric | Evaluation metric name (MAE, RMSE or WAPE) |
| model_metrics.csv | value | Calculated metric value |
| forecast_next_week.csv | forecast_week | Week being forecast |
| forecast_next_week.csv | forecast_units | Predicted units for the SKU |
| forecast_next_week.csv | method | Forecasting method used |

## Grain
- Raw sales: one row per SKU per calendar date.
- Weekly demand: one row per SKU per week.
- Backtest: one row per SKU per held-out week.
- Next-week forecast: one row per SKU for the next forecast week.
