TRUNCATE TABLE staging_retail_sales;

LOAD DATA LOCAL INFILE '/opt/airflow/data/retail_sales_2025.csv'
INTO TABLE staging_retail_sales
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(sale_id, store_id, product_id, quantity, price, sale_date, region);
