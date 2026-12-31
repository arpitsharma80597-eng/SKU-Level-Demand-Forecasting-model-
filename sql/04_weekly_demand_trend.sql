-- Total weekly demand across all SKUs.
SELECT DATE_TRUNC('week', sale_date)::date AS week_start,
       SUM(units_sold) AS total_units
FROM sales
WHERE sale_date IS NOT NULL AND sku IS NOT NULL
  AND TRIM(sku) <> '' AND units_sold >= 0
GROUP BY DATE_TRUNC('week', sale_date)::date
ORDER BY week_start;
