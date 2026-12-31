"""End-to-end SKU-level weekly demand forecasting demo."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
RNG = np.random.default_rng(42)


def make_sample_data():
    dates = pd.date_range("2024-01-01", "2024-09-30", freq="D")
    rows = []
    for sku_num in range(1, 13):
        sku = f"SKU{sku_num:03d}"
        base = 8 + sku_num * 1.7
        for date in dates:
            weekday_factor = 1.15 if date.dayofweek in (4, 5) else 0.92
            trend_factor = 1 + (date - dates[0]).days / 1200
            units = max(0, int(round(RNG.normal(base * weekday_factor * trend_factor, 3.2))))
            rows.append((date, sku, units))
    sales = pd.DataFrame(rows, columns=["date", "sku", "units_sold"])
    sales.to_csv(DATA / "raw_sales.csv", index=False)
    return sales


def clean_and_aggregate(sales):
    sales = sales.copy()
    sales["date"] = pd.to_datetime(sales["date"], errors="coerce")
    sales["units_sold"] = pd.to_numeric(sales["units_sold"], errors="coerce")
    sales = sales.dropna(subset=["date", "sku", "units_sold"])
    sales = sales[sales["units_sold"] >= 0]
    sales["week_start"] = sales["date"].dt.to_period("W-SUN").dt.start_time
    weekly = (sales.groupby(["sku", "week_start"], as_index=False)["units_sold"]
              .sum().rename(columns={"units_sold": "weekly_units"}))
    weekly.to_csv(DATA / "weekly_demand.csv", index=False)
    return weekly


def forecast_from_history(history, horizon=1, window=4):
    """Return a simple moving-average forecast from the latest observed weeks."""
    values = history.sort_values("week_start")["weekly_units"].tail(window)
    if values.empty:
        return 0.0
    return float(values.mean())


def run_backtest(weekly):
    weeks = sorted(weekly["week_start"].unique())
    test_weeks = weeks[-4:]
    rows = []
    for test_week in test_weeks:
        for sku in sorted(weekly["sku"].unique()):
            history = weekly[(weekly["sku"] == sku) & (weekly["week_start"] < test_week)]
            actual_rows = weekly[(weekly["sku"] == sku) & (weekly["week_start"] == test_week)]
            if history.empty or actual_rows.empty:
                continue
            prediction = forecast_from_history(history)
            rows.append({
                "sku": sku,
                "week_start": pd.Timestamp(test_week),
                "actual_units": float(actual_rows.iloc[0]["weekly_units"]),
                "forecast_units": prediction,
                "absolute_error": abs(float(actual_rows.iloc[0]["weekly_units"]) - prediction),
            })
    result = pd.DataFrame(rows)
    result.to_csv(DATA / "backtest_results.csv", index=False)
    return result


def calculate_metrics(backtest):
    if backtest.empty:
        metrics = pd.DataFrame([{"metric": "MAE", "value": np.nan},
                                {"metric": "RMSE", "value": np.nan},
                                {"metric": "WAPE", "value": np.nan}])
    else:
        errors = backtest["actual_units"] - backtest["forecast_units"]
        denominator = backtest["actual_units"].sum()
        metrics = pd.DataFrame([
            {"metric": "MAE", "value": float(errors.abs().mean())},
            {"metric": "RMSE", "value": float(np.sqrt((errors ** 2).mean()))},
            {"metric": "WAPE", "value": float(errors.abs().sum() / denominator) if denominator else np.nan},
        ])
    metrics.to_csv(DATA / "model_metrics.csv", index=False)
    return metrics


def forecast_next_week(weekly):
    latest_week = weekly["week_start"].max()
    next_week = latest_week + pd.Timedelta(days=7)
    rows = []
    for sku in sorted(weekly["sku"].unique()):
        history = weekly[weekly["sku"] == sku]
        rows.append({"sku": sku, "forecast_week": next_week,
                     "forecast_units": round(forecast_from_history(history), 1),
                     "method": "4-week moving average"})
    forecast = pd.DataFrame(rows)
    forecast.to_csv(DATA / "forecast_next_week.csv", index=False)
    return forecast


def main():
    sales = make_sample_data()
    weekly = clean_and_aggregate(sales)
    backtest = run_backtest(weekly)
    metrics = calculate_metrics(backtest)
    forecast = forecast_next_week(weekly)
    print("Pipeline completed successfully.")
    print(f"Raw rows: {len(sales):,} | Weekly rows: {len(weekly):,}")
    print("\nBacktest metrics:")
    print(metrics.to_string(index=False))
    print(f"\nNext-week forecasts created: {len(forecast)} SKUs")


if __name__ == "__main__":
    main()
