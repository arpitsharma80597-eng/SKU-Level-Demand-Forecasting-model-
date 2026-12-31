-- PostgreSQL staging table for the raw_sales.csv file.
-- Import sale_date as DATE, sku as TEXT and units_sold as INTEGER.
CREATE TABLE IF NOT EXISTS sales (
    sale_date DATE,
    sku TEXT,
    units_sold INTEGER
);
