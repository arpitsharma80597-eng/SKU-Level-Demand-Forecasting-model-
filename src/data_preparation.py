"""Functions for creating, validating and aggregating sample sales data."""
from datetime import date
import math
import pandas as pd


def generate_sample_sales(start_date, end_date, sku_count):
    """Create deterministic sample daily sales for a configurable number of SKUs."""
    dates = pd.date_range(start_date, end_date, freq="D")
    rows = []
    for sku_number in range(1, sku_count + 1):
        sku = f"SKU{sku_number:03d}"
        base_demand = 8 + sku_number * 1.7
        for day_number, sale_date in enumerate(dates):
            weekday_factor = 1.15 if sale_date.dayofweek in (4, 5) else 0.92
            trend_factor = 1 + day_number / 1200
            # A deterministic wave keeps this sample reproducible without external data.
            small_variation = math.sin(sku_number * 12.9898 + day_number * 78.233) * 3.2
            demand = base_demand * weekday_factor * trend_factor + small_variation
            units_sold = max(0, math.floor(demand + 0.5))
            rows.append((sale_date.date().isoformat(), sku, units_sold))
    return pd.DataFrame(rows, columns=["sale_date", "sku", "units_sold"])


def clean_sales(sales):
    """Standardize fields and return cleaned rows plus a compact quality report."""
    cleaned = sales.copy()
    cleaned["sale_date"] = pd.to_datetime(cleaned["sale_date"], errors="coerce")
    cleaned["sku"] = cleaned["sku"].astype("string").str.strip()
    cleaned["units_sold"] = pd.to_numeric(cleaned["units_sold"], errors="coerce")

    missing_date = int(cleaned["sale_date"].isna().sum())
    missing_sku = int((cleaned["sku"].isna() | cleaned["sku"].eq("")).sum())
    missing_units = int(cleaned["units_sold"].isna().sum())
    negative_units = int((cleaned["units_sold"] < 0).sum())
    duplicate_keys = int(cleaned.duplicated(["sale_date", "sku"]).sum())

    valid = (
        cleaned["sale_date"].notna()
        & cleaned["sku"].notna()
        & cleaned["sku"].ne("")
        & cleaned["units_sold"].notna()
        & cleaned["units_sold"].ge(0)
    )
    cleaned = cleaned.loc[valid].copy()
    cleaned["units_sold"] = cleaned["units_sold"].astype(int)
    quality = pd.DataFrame([
        {"check": "input_rows", "issue_count": len(sales), "status": "INFO"},
        {"check": "missing_dates", "issue_count": missing_date, "status": "PASS" if missing_date == 0 else "REVIEW"},
        {"check": "missing_skus", "issue_count": missing_sku, "status": "PASS" if missing_sku == 0 else "REVIEW"},
        {"check": "missing_units", "issue_count": missing_units, "status": "PASS" if missing_units == 0 else "REVIEW"},
        {"check": "negative_units", "issue_count": negative_units, "status": "PASS" if negative_units == 0 else "REVIEW"},
        {"check": "duplicate_sale_date_sku", "issue_count": duplicate_keys, "status": "PASS" if duplicate_keys == 0 else "REVIEW"},
        {"check": "valid_rows_after_cleaning", "issue_count": len(cleaned), "status": "INFO"},
    ])
    return cleaned, quality


def aggregate_weekly(cleaned_sales):
    """Aggregate daily units into Monday-starting calendar weeks by SKU."""
    data = cleaned_sales.copy()
    data["week_start"] = data["sale_date"].dt.to_period("W-SUN").dt.start_time
    weekly = (
        data.groupby(["sku", "week_start"], as_index=False)["units_sold"]
        .sum()
        .rename(columns={"units_sold": "weekly_units"})
        .sort_values(["sku", "week_start"])
        .reset_index(drop=True)
    )
    return weekly
