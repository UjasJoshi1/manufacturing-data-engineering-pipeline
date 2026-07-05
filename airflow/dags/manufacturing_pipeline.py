from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "Ujas",
    "depends_on_past": False,
    "retries": 1,
}

with DAG(
    dag_id="manufacturing_pipeline",
    description="Manufacturing Data Engineering Pipeline",
    default_args=default_args,
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    tags=["etl", "manufacturing", "mysql"],
) as dag:

    load_data = BashOperator(
        task_id="load_data",
        bash_command="""
docker exec manufacturing_etl python /app/python/load_to_mysql.py
""",
    )

    build_warehouse = BashOperator(
        task_id="build_warehouse",
        bash_command="""
docker exec manufacturing_etl python /app/python/build_warehouse.py
""",
    )

    validation = BashOperator(
        task_id="validation",
        bash_command="""
docker exec manufacturing_etl python /app/python/validation_rules.py
""",
    )

    data_quality = BashOperator(
        task_id="data_quality_report",
        bash_command="""
docker exec manufacturing_etl python /app/python/data_quality_report.py
""",
    )

    load_data >> build_warehouse >> validation >> data_quality