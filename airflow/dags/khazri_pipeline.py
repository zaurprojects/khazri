from datetime import datetime

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

with DAG(
    dag_id="khazri_pipeline",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
):
    collect = BashOperator(
        task_id="collect",
        bash_command="cd /opt/khazri && /home/airflow/khazri-venv/bin/python src/khazri/collect.py",
    )
    load = BashOperator(
        task_id="load",
        bash_command="cd /opt/khazri && /home/airflow/khazri-venv/bin/python src/khazri/load.py",
    )
    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=(
            "cd /opt/khazri/dbt && /home/airflow/khazri-venv/bin/dbt build "
            "--target-path /tmp/dbt_target --log-path /tmp/dbt_logs"
        ),
    )

    collect >> load >> dbt_build