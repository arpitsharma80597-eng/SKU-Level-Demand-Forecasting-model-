"""Basic checks for the SKU forecasting pipeline."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import run_pipeline as pipeline


def test_clean_and_aggregate_removes_invalid_rows():
    sample = pd.DataFrame({
        "date": ["2024-01-01", "2024-01-02", "not-a-date"],
        "sku": ["A", "A", "A"],
        "units_sold": [3, -2, 5],
    })
    weekly = pipeline.clean_and_aggregate(sample)
    assert len(weekly) == 1
    assert weekly.iloc[0]["weekly_units"] == 3


def test_forecast_uses_latest_four_weeks():
    history = pd.DataFrame({
        "week_start": pd.date_range("2024-01-01", periods=5, freq="7D"),
        "weekly_units": [10, 20, 30, 40, 50],
    })
    assert pipeline.forecast_from_history(history) == 35.0


def test_empty_history_returns_zero():
    history = pd.DataFrame(columns=["week_start", "weekly_units"])
    assert pipeline.forecast_from_history(history) == 0.0
