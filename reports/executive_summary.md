# Executive summary

## Project scope
This project demonstrates an end-to-end SKU-level demand forecasting workflow using generated sample sales. It includes data checks, weekly aggregation, a moving-average baseline, time-based backtesting and business reporting.

## Dataset profile
- Daily sales records: **3,360**
- Unique SKUs: **12**
- Complete Monday-to-Sunday periods: **40**
- Date range: **2024-01-01 to 2024-10-06**
- Data type: **synthetic demonstration data**

## Backtest results
The final four weeks were held out in time order. Each forecast was based only on observations available before its test week.

| Metric | Result |
|---|---:|
| MAE | 2.30 units |
| RMSE | 2.73 units |
| WAPE | 1.43% |
| SKU-week observations | 48 |

## Highest next-week forecast estimates
| SKU | Forecast units |
|---|---:|
| SKU012 | 238.75 |
| SKU011 | 224.50 |
| SKU010 | 210.50 |
| SKU009 | 196.75 |
| SKU008 | 182.00 |

## Recommendation
Use the moving average as an explainable baseline for planning discussions, not as an automatic purchasing instruction. Validate it on verified company sales and inventory data before operational use.

## Important limitation
All sales rows are synthetic. The reported accuracy describes only this generated sample and is not evidence of performance for a real retailer.
