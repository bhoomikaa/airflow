from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="hello_world_bash",
    start_date=datetime(2025, 1, 1, 2, 0),   # starts Jan 1, 2025 at 2 AM
    end_date=datetime(2026, 1, 1, 2, 0),     # stops on Jan 1, 2026 at 2 AM
    schedule_interval="0 2 * * *",           # every day at 2 AM
    catchup=False,
) as dag:

    # Task 1
    hello = BashOperator(
        task_id="say_hello",
        bash_command='echo "Hello, world!"'
    )

    # Task 2 (downstream of task 1)
    hello2 = BashOperator(
        task_id="say_hello_second",
        bash_command='echo "Hello, this is second task"'
    )

    # Define dependency (Task 2 runs after Task 1)
    hello >> hello2

