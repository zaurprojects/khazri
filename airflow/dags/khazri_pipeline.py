from datetime import datetime

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

with DAG(
    dag_id="khazri_pipeline",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
):
    collect = BashOperator(task_id="collect", bash_command="echo collecting")
    load = BashOperator(task_id="load", bash_command="echo loading")
    dbt_build = BashOperator(task_id="dbt_build", bash_command="echo building")

    collect >> load >> dbt_build