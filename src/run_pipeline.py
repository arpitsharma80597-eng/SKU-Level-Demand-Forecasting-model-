"""Run the complete SKU-level demand forecasting workflow."""
import json
from pathlib import Path
import pandas as pd

from data_preparation import generate_sample_sales, clean_sales, aggregate_weekly
from forecasting import run_backtest, forecast_next_week
from evaluation import calculate_metrics, calculate_sku_metrics, build_sku_demand_summary

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
CONFIG_PATH = ROOT / "config" / "forecast_config.json"


def load_config():
    """Read project settings from the JSON configuration file."""
    with CONFIG_PATH.open("r", encoding="utf-8") as config_file:
        return json.load(config_file)


def main():
    DATA_DIR.mkdir(exist_ok=True)
    config = load_config()
    window = int(config["moving_average_window_weeks"])
    backtest_weeks = int(config["backtest_weeks"])

    raw_sales = generate_sample_sales(
        config["data_start"], config["data_end"], int(config["sku_count"])
    )
    raw_sales.to_csv(DATA_DIR / "raw_sales.csv", index=False)

    cleaned_sales, quality_report = clean_sales(raw_sales)
    quality_report.to_csv(DATA_DIR / "data_quality_report.csv", index=False)

    weekly = aggregate_weekly(cleaned_sales)
    weekly.to_csv(DATA_DIR / "weekly_demand.csv", index=False)

    backtest = run_backtest(weekly, window=window, backtest_weeks=backtest_weeks)
    backtest.to_csv(DATA_DIR / "backtest_results.csv", index=False)

    metrics = calculate_metrics(backtest)
    metrics.to_csv(DATA_DIR / "model_metrics.csv", index=False)

    sku_metrics = calculate_sku_metrics(backtest)
    sku_metrics.to_csv(DATA_DIR / "sku_metrics.csv", index=False)

    demand_summary = build_sku_demand_summary(weekly)
    demand_summary.to_csv(DATA_DIR / "sku_demand_summary.csv", index=False)

    forecasts = forecast_next_week(weekly, window=window)
    forecasts.to_csv(DATA_DIR / "forecast_next_week.csv", index=False)

    print("Pipeline completed successfully.")
    print(f"Raw rows: {len(raw_sales):,}")
    print(f"Clean rows: {len(cleaned_sales):,}")
    print(f"SKUs: {weekly['sku'].nunique()} | Weeks: {weekly['week_start'].nunique()}")
    print("\nBacktest metrics:")
    print(metrics.to_string(index=False))
    print(f"\nNext-week forecasts created: {len(forecasts)} SKUs")
    print(f"Output folder: {DATA_DIR}")


if __name__ == "__main__":
    main()
