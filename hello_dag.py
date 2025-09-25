from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def diga_ola():
    print("Olá Douglacir! Airflow está funcionando 🎉")

with DAG(
    dag_id="hello_dag",
    start_date=datetime(2023, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["teste"],
) as dag:
    tarefa = PythonOperator(
        task_id="diga_ola",
        python_callable=diga_ola
    )