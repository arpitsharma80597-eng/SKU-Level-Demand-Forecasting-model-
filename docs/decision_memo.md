# Business decision memo: SKU-level demand forecasting

## Decision question
Can a simple, explainable baseline provide a useful first estimate of next-week demand for each SKU?

## Data and approach
The demonstration uses reproducible synthetic daily sales for 12 SKUs over 40 complete Monday-to-Sunday weeks. Daily sales are cleaned and aggregated into weekly demand. The forecast for each SKU is the mean of its latest four observed weeks.

## Validation approach
The final four weeks are held out in time order. A prediction for each held-out week uses only observations from earlier weeks. Overall results are summarized with mean absolute error (MAE), root mean squared error (RMSE) and weighted absolute percentage error (WAPE). SKU-level error outputs are also generated so that performance differences are visible.

## How to use the outputs
- Review `data/forecast_next_week.csv` for the next-week baseline estimate.
- Review `data/sku_metrics.csv` to identify SKUs with comparatively high forecast error.
- Review `data/data_quality_report.csv` before interpreting the outputs.
- Use the charts in `reports/` as a quick overview of the synthetic demand profile.

## Recommendation
Treat this moving-average model as a benchmark for discussion, not as an automatic replenishment instruction. Before operational use, test it on verified sales data and consider promotions, pricing, holidays, stock-outs, returns, lead times, minimum order quantities and product life cycles. Compare it with seasonal-naive and other forecasting approaches.

## Limitations
The generated data is synthetic, and the model intentionally avoids advanced feature engineering. The reported accuracy reflects only this demonstration dataset; it is not evidence of performance for a real business.
