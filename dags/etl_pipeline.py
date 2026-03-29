from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from extract.extract import run_extract
from transform.transform import run_transform
from load.load import run_load

default_args = {
    "owner": "airflow",
    "retries": 1,
}

with DAG(
    dag_id="ecommerce_etl_pipeline",
    default_args=default_args,
    description="E-Commerce Orders ETL Pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["ecommerce", "etl"],
) as dag:

    extract_task = PythonOperator(
        task_id="extract",
        python_callable=run_extract,
    )

    transform_task = PythonOperator(
        task_id="transform",
        python_callable=run_transform,
    )

    load_task = PythonOperator(
        task_id="load",
        python_callable=run_load,
    )

    extract_task >> transform_task >> load_task
