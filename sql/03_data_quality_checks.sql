-- Data quality checks to run before forecasting
SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN sale_date IS NULL THEN 1 ELSE 0 END) AS missing_dates,
    SUM(CASE WHEN sku IS NULL OR TRIM(sku) = '' THEN 1 ELSE 0 END) AS missing_skus,
    SUM(CASE WHEN units_sold IS NULL THEN 1 ELSE 0 END) AS missing_units,
    SUM(CASE WHEN units_sold < 0 THEN 1 ELSE 0 END) AS negative_units
FROM sales;
