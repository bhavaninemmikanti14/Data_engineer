-- Remove negative or zero quantities
DELETE FROM staging_retail_sales WHERE quantity <= 0 OR price <= 0;

TRUNCATE TABLE curated_retail_sales;

INSERT INTO curated_retail_sales (region, total_sales, total_orders, avg_ticket, latest_sale_date)
SELECT
    region,
    SUM(quantity * price) AS total_sales,
    COUNT(sale_id) AS total_orders,
    ROUND(SUM(quantity * price) / COUNT(sale_id), 2) AS avg_ticket,
    MAX(sale_date) AS latest_sale_date
FROM staging_retail_sales
GROUP BY region;
