-- Weekly demand by SKU (PostgreSQL syntax)
SELECT
    sku,
    DATE_TRUNC('week', sale_date)::date AS week_start,
    SUM(units_sold) AS weekly_units
FROM sales
WHERE sale_date IS NOT NULL
  AND units_sold >= 0
GROUP BY sku, DATE_TRUNC('week', sale_date)::date
ORDER BY sku, week_start;
