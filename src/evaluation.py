"""Forecast accuracy calculations at overall and SKU level."""
import numpy as np
import pandas as pd


def calculate_metrics(backtest):
    """Return MAE, RMSE and WAPE for all SKU-week backtest rows."""
    if backtest.empty:
        return pd.DataFrame([
            {"metric": "MAE", "value": np.nan, "observations": 0},
            {"metric": "RMSE", "value": np.nan, "observations": 0},
            {"metric": "WAPE", "value": np.nan, "observations": 0},
        ])
    errors = backtest["actual_units"] - backtest["forecast_units"]
    actual_total = float(backtest["actual_units"].sum())
    values = {
        "MAE": float(errors.abs().mean()),
        "RMSE": float(np.sqrt((errors ** 2).mean())),
        "WAPE": float(errors.abs().sum() / actual_total) if actual_total else np.nan,
    }
    return pd.DataFrame([
        {"metric": name, "value": value, "observations": len(backtest)}
        for name, value in values.items()
    ])


def calculate_sku_metrics(backtest):
    """Calculate absolute error and WAPE separately for each SKU."""
    if backtest.empty:
        return pd.DataFrame(columns=["sku", "mae", "wape", "observations"])
    rows = []
    for sku, group in backtest.groupby("sku"):
        errors = group["actual_units"] - group["forecast_units"]
        actual_total = float(group["actual_units"].sum())
        rows.append({
            "sku": sku,
            "mae": float(errors.abs().mean()),
            "wape": float(errors.abs().sum() / actual_total) if actual_total else np.nan,
            "observations": len(group),
        })
    return pd.DataFrame(rows).sort_values("sku").reset_index(drop=True)


def build_sku_demand_summary(weekly_demand):
    """Summarize historical weekly demand for each SKU."""
    summary = (
        weekly_demand.groupby("sku")["weekly_units"]
        .agg(total_units="sum", avg_weekly_units="mean",
             median_weekly_units="median", min_weekly_units="min",
             max_weekly_units="max", active_weeks="count")
        .reset_index()
    )
    return summary.round(2)
