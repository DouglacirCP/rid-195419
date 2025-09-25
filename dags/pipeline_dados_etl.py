from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from bronze_etl import upload_raw_data_to_bronze
from prata_etl import process_bronze_to_silver
from ouro_etl import process_silver_to_gold

default_args = {
    'start_date': datetime(2025, 9, 25),
}

with DAG(
    dag_id='pipeline_dados_etl',
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
    description='Pipeline ETL com Bronze, Prata e Ouro',
    tags=['etl', 'dados'],
) as dag:

    tarefa_bronze = PythonOperator(
        task_id='upload_raw_data_to_bronze',
        python_callable=upload_raw_data_to_bronze,
    )

    tarefa_prata = PythonOperator(
        task_id='process_bronze_to_silver',
        python_callable=process_bronze_to_silver,
    )

    tarefa_ouro = PythonOperator(
        task_id='process_silver_to_gold',
        python_callable=process_silver_to_gold,
    )

    tarefa_bronze >> tarefa_prata >> tarefa_ouro