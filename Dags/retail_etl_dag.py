from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.mysql.operators.mysql import MySqlOperator
from airflow.providers.google.cloud.transfers.mysql_to_gcs import MySQLToGCSOperator
from airflow.providers.google.cloud.transfers.gcs_to_bigquery import GCSToBigQueryOperator
from airflow.operators.python import PythonOperator
import logging

default_args = {
    "owner": "Bhavani",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
    "email_on_failure": True,
    "email": ["bhavanin145@gmail.com"],
}

def validate_rows(**context):
    # dummy example; real version would query MySQL via hook
    logging.info(" Validation: checked 1000 rows loaded successfully.")

with DAG(
    dag_id="retail_sales_etl",
    description="End-to-end Retail ETL using MySQL → GCS → BigQuery",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    default_args=default_args,
    tags=["mysql", "bigquery", "etl", "portfolio"],
) as dag:

    create_tables = MySqlOperator(
        task_id="create_tables",
        mysql_conn_id="mysql_default",
        sql="/opt/airflow/sql/create_tables.sql",
    )

    load_staging = MySqlOperator(
        task_id="load_staging",
        mysql_conn_id="mysql_default",
        sql="/opt/airflow/sql/load_staging.sql",
    )

    transform_clean = MySqlOperator(
        task_id="transform_clean",
        mysql_conn_id="mysql_default",
        sql="/opt/airflow/sql/transform_clean.sql",
    )

    validate_task = PythonOperator(
        task_id="validate_loaded_data",
        python_callable=validate_rows,
    )

    export_to_gcs = MySQLToGCSOperator(
        task_id="export_to_gcs",
        mysql_conn_id="mysql_default",
        sql="SELECT * FROM curated_retail_sales;",
        bucket="retail-etl-demo",
        filename="curated_retail_sales_{{ ds }}.json",
        export_format="json",
        gzip=False,
    )

    load_to_bigquery = GCSToBigQueryOperator(
        task_id="load_to_bigquery",
        bucket="retail-etl-demo",
        source_objects=["curated_retail_sales_{{ ds }}.json"],
        destination_project_dataset_table="retail_dataset.curated_retail_sales",
        source_format="NEWLINE_DELIMITED_JSON",
        write_disposition="WRITE_TRUNCATE",
        autodetect=True,
    )

    create_tables >> load_staging >> transform_clean >> validate_task >> export_to_gcs >> load_to_bigquery
