-- SKU-level demand profile for prioritizing review.
SELECT sku,
       COUNT(DISTINCT DATE_TRUNC('week', sale_date)) AS active_weeks,
       SUM(units_sold) AS total_units,
       ROUND(AVG(units_sold)::numeric, 2) AS avg_daily_units,
       MIN(sale_date) AS first_sale_date,
       MAX(sale_date) AS latest_sale_date
FROM sales
WHERE sale_date IS NOT NULL AND sku IS NOT NULL
  AND TRIM(sku) <> '' AND units_sold >= 0
GROUP BY sku
ORDER BY total_units DESC;
