# Forecasting methodology

## 1. Business question
How many units of each SKU should the business expect to sell in the next week? The output is a planning baseline, not an automated purchase order.

## 2. Data used
The demo creates synthetic daily sales for 12 SKUs from 1 January to 30 September 2024. The random seed is fixed so that rerunning the pipeline produces reproducible sample data. The dataset is not real customer or company data.

## 3. Preparation
- Parse the transaction date and convert units to numeric values.
- Remove rows with missing dates, SKU identifiers or unit values.
- Exclude negative units because this simple demonstration treats the input as sales quantities, not returns.
- Group daily sales into Monday-to-Sunday weeks for each SKU.

## 4. Baseline model
For each SKU, the forecast is the arithmetic mean of its latest four completed weekly demand values. This moving-average baseline is transparent and easy to explain. It does not explicitly model trend, seasonality, promotions or stock-outs.

## 5. Backtesting
The last four observed weeks are evaluated one at a time. For each test week, the model only receives observations dated before that week. This preserves time order and avoids using future observations to predict the past.

## 6. Evaluation
- **MAE:** average absolute error in units.
- **RMSE:** square root of average squared error; larger misses receive more weight.
- **WAPE:** total absolute error divided by total actual demand.

Metrics are calculated across SKU-week observations. They should be interpreted alongside SKU-level errors and business context.

## 7. Business use and limitations
Use the forecast as a starting point for replenishment discussions and review unusually high or low SKU forecasts manually. Synthetic data cannot establish real-world accuracy. Before operational use, validate data completeness, account for stock-outs and returns, compare seasonal and naïve baselines, and monitor error over time.
