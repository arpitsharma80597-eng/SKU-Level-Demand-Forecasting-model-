"""Unit tests for data cleaning, forecasting and evaluation."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from data_preparation import clean_sales, aggregate_weekly
from forecasting import moving_average_forecast, run_backtest
from evaluation import calculate_metrics


def test_clean_sales_removes_invalid_rows():
    sample = pd.DataFrame({
        "sale_date": ["2024-01-01", "2024-01-02", "bad-date", "2024-01-04"],
        "sku": ["A", "A", "A", " "],
        "units_sold": [3, -2, 5, 6],
    })
    cleaned, quality = clean_sales(sample)
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["units_sold"] == 3
    assert int(quality.loc[quality["check"] == "negative_units", "issue_count"].iloc[0]) == 1


def test_weekly_aggregation_uses_monday_start():
    sample = pd.DataFrame({
        "sale_date": pd.to_datetime(["2024-01-01", "2024-01-07"]),
        "sku": ["A", "A"],
        "units_sold": [3, 4],
    })
    weekly = aggregate_weekly(sample)
    assert len(weekly) == 1
    assert weekly.iloc[0]["week_start"] == pd.Timestamp("2024-01-01")
    assert weekly.iloc[0]["weekly_units"] == 7


def test_moving_average_uses_latest_four_observations():
    history = pd.DataFrame({
        "week_start": pd.date_range("2024-01-01", periods=5, freq="7D"),
        "weekly_units": [10, 20, 30, 40, 50],
    })
    assert moving_average_forecast(history, window=4) == 35.0


def test_backtest_does_not_use_future_weeks():
    weekly = pd.DataFrame({
        "sku": ["A"] * 6,
        "week_start": pd.date_range("2024-01-01", periods=6, freq="7D"),
        "weekly_units": [10, 20, 30, 40, 50, 60],
    })
    result = run_backtest(weekly, window=2, backtest_weeks=1)
    assert len(result) == 1
    assert result.iloc[0]["forecast_units"] == 45.0
    assert result.iloc[0]["actual_units"] == 60.0


def test_metric_calculations():
    backtest = pd.DataFrame({
        "actual_units": [10.0, 20.0],
        "forecast_units": [8.0, 22.0],
    })
    metrics = calculate_metrics(backtest).set_index("metric")["value"]
    assert metrics["MAE"] == 2.0
    assert metrics["RMSE"] == 2.0
    assert metrics["WAPE"] == 4 / 30
