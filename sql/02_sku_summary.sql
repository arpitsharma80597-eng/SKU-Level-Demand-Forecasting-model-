-- Basic demand profile for each SKU
SELECT
    sku,
    COUNT(DISTINCT DATE_TRUNC('week', sale_date)) AS active_weeks,
    SUM(units_sold) AS total_units,
    AVG(units_sold) AS avg_daily_units,
    MAX(sale_date) AS latest_sale_date
FROM sales
WHERE sale_date IS NOT NULL
  AND units_sold >= 0
GROUP BY sku
ORDER BY total_units DESC;
