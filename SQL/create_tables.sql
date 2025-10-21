CREATE TABLE IF NOT EXISTS staging_retail_sales (
    sale_id INT,
    store_id INT,
    product_id INT,
    quantity INT,
    price DECIMAL(10,2),
    sale_date DATE,
    region VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS curated_retail_sales (
    region VARCHAR(50),
    total_sales DECIMAL(12,2),
    total_orders INT,
    avg_ticket DECIMAL(10,2),
    latest_sale_date DATE
);
