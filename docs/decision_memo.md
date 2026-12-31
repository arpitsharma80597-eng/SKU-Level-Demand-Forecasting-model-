# Short decision memo

## Objective
Estimate near-term weekly demand for each SKU to support replenishment planning.

## Approach
A four-week moving average is used as the baseline. It is transparent, quick to calculate, and provides a benchmark for more complex models.

## How performance is measured
- **MAE:** average absolute difference between actual and predicted units.
- **RMSE:** gives larger errors more weight.
- **WAPE:** total absolute error divided by total actual demand.

## Recommendation
Use the baseline as a starting benchmark, not as an automated purchasing decision. Review errors by SKU, check for stock-outs and promotions, and compare with seasonal or machine-learning models before operational use.
