Author: Bhavani Nemmikanti
Role:Data Engineer
Tech Stack: Airflow • MySQL • BigQuery • Python • SQL

## Project Overview

This project demonstrates an end-to-end data engineering pipeline that ingests, cleans, transforms, and loads retail sales data into Google BigQuery for analytics.

The goal is to replicate a real-world data workflow — from raw ingestion in MySQL to cloud-based analytics in BigQuery — using Apache Airflow for orchestration.

The project showcases ETL best practices such as modular SQL scripts, idempotent transformations, data-quality logging, and cloud integration.

## Architecture Diagram

┌────────────────────────┐
│ Retail Sales CSV │
└──────────┬─────────────┘
│
▼
┌──────────────────────────┐
│ MySQL (Staging Layer) │
└──────────┬───────────────┘
│
▼
┌──────────────────────────┐
│ MySQL (Curated Layer) │
└──────────┬───────────────┘
│
▼
┌──────────────────────────┐
│ Google BigQuery │
│ (Analytics & Reporting) │
└──────────────────────────┘

## Components

Component Description
Airflow DAG Orchestrates all ETL steps
MySQL (staging & curated) Stores raw and processed data
SQL Scripts Handles transformations, cleansing, and aggregations
BigQuery Load Loads curated data into BigQuery for dashboards
Utilities (utils.py) Optional helper for logging, validation, and DQ audits

## Folder Structure

retail_sales_pipeline/
├── dags/
│ └── retail_sales_etl.py
├── sql/
│ ├── 01_create_tables.sql
│ ├── 02_load_staging.sql
│ └── 03_transform_full.sql
├── data/
│ └── retail_sales_2025.csv
└── README.md

## Pipeline Flow

Step 1️ — Create Tables

Initializes MySQL tables:

staging_retail_sales

curated_retail_sales

dq_audit_log

Step 2️ — Load Raw Data

Loads raw sales data (retail_sales_2025.csv) into the staging layer using
LOAD DATA LOCAL INFILE (MySQL bulk load).

Step 3️ — Transform & Clean

Cleans and prepares data:

Removes invalid quantities/prices

Handles missing product or store IDs

Normalizes currencies (EUR/INR/GBP → USD)

Aggregates sales per region

Logs data-quality metrics in dq_audit_log

Step 4️ — Validate Curated Layer

Verifies total row count, checks distinct regions, ensures non-empty dataset.

Step 5️ — Export and Load to BigQuery

Exports curated data to Google Cloud Storage, then loads it into
BigQuery dataset: retail_analytics.curated_retail_sales

## Airflow DAG Flow

create_tables
│
▼
load_staging
│
▼
transform_clean
│
▼
validate_curated
│
▼
export_to_gcs
│
▼
load_to_bigquery

## Tools & Operators Used

Tool / Operator Purpose
MySqlOperator Executes SQL scripts for table creation, loading, and transformation
PythonOperator Handles data validation and logging
MySQLToGCSOperator Exports curated data from MySQL to GCS
GCSToBigQueryOperator Loads the exported data into BigQuery
MySqlHook Reads metadata for data-quality checks
Airflow Variables Stores runtime configuration (dataset, bucket, etc.)

## Setup & Execution Guide

1️: Prerequisites

Docker (for MySQL)

Airflow 2.6+ installed

GCP Project with BigQuery & GCS enabled

Service account key JSON (with permissions for BigQuery + GCS)

2️: Start MySQL
docker run --name mysql8 \
 -e MYSQL_ROOT_PASSWORD=root \
 -e MYSQL_DATABASE=retaildb \
 -p 3306:3306 -d mysql:8.0 --local-infile=1

3️: Configure Airflow Connections
Conn ID Type Description
mysql_default MySQL Host=localhost, Schema=retaildb, Login=root, Password=root
google_cloud_default Google Cloud Use service account key JSON
4️: Install Providers
pip install apache-airflow-providers-mysql
pip install apache-airflow-providers-google

5️: Place Files
Folder Location
DAGs /opt/airflow/dags
SQL scripts /opt/airflow/sql
CSV Data /opt/airflow/data
Utils /opt/airflow/includes
6️: Trigger the Pipeline

Open Airflow UI → http://localhost:8080

Turn on retail_sales_etl

Trigger manually or wait for schedule

##Example Outputs
##BigQuery Table: retail_analytics.curated_retail_sales
region total_sales total_orders avg_ticket latest_sale_date
US 1450.50 20 72.53 2025-02-10
EU 1320.40 18 73.35 2025-02-10
UK 990.00 15 66.00 2025-02-09
IN 185.20 17 10.90 2025-02-10

## Data Quality Log (MySQL: dq_audit_log)

| audit_ts | total
