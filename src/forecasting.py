"""Baseline forecasting and time-ordered backtesting functions."""
import pandas as pd


def moving_average_forecast(history, window=4):
    """Average the latest available weekly observations for one SKU."""
    values = history.sort_values("week_start")["weekly_units"].tail(window)
    if values.empty:
        return 0.0
    return float(values.mean())


def run_backtest(weekly_demand, window=4, backtest_weeks=4):
    """Evaluate on the latest weeks; each prediction uses earlier weeks only."""
    all_weeks = sorted(weekly_demand["week_start"].dropna().unique())
    test_weeks = all_weeks[-backtest_weeks:]
    rows = []
    for test_week in test_weeks:
        for sku in sorted(weekly_demand["sku"].unique()):
            history = weekly_demand[
                (weekly_demand["sku"] == sku)
                & (weekly_demand["week_start"] < test_week)
            ]
            actual_rows = weekly_demand[
                (weekly_demand["sku"] == sku)
                & (weekly_demand["week_start"] == test_week)
            ]
            if history.empty or actual_rows.empty:
                continue
            prediction = moving_average_forecast(history, window=window)
            actual = float(actual_rows.iloc[0]["weekly_units"])
            rows.append({
                "sku": sku,
                "week_start": pd.Timestamp(test_week),
                "actual_units": actual,
                "forecast_units": prediction,
                "absolute_error": abs(actual - prediction),
            })
    return pd.DataFrame(rows)


def forecast_next_week(weekly_demand, window=4):
    """Create one next-week forecast for every SKU."""
    latest_week = weekly_demand["week_start"].max()
    if pd.isna(latest_week):
        return pd.DataFrame(columns=["sku", "forecast_week", "forecast_units", "method"])
    forecast_week = latest_week + pd.Timedelta(days=7)
    rows = []
    for sku in sorted(weekly_demand["sku"].unique()):
        history = weekly_demand[weekly_demand["sku"] == sku]
        rows.append({
            "sku": sku,
            "forecast_week": forecast_week,
            "forecast_units": round(moving_average_forecast(history, window=window), 2),
            "method": f"{window}-week moving average",
        })
    return pd.DataFrame(rows)
