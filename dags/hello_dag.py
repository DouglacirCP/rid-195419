from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def extrair_dados():
    print("🔄 Extraindo dados...")

def limpar_dados():
    print("🧹 Limpando dados...")

def transformar_dados():
    print("🔧 Transformando dados...")

def salvar_dados():
    print("💾 Salvando dados...")

default_args = {
    'start_date': datetime(2025, 9, 25),
}

with DAG(
    dag_id='pipeline_dados_etl',
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
    description='Pipeline ETL com tarefas sequenciais',
    tags=['etl', 'dados'],
) as dag:

    tarefa_extrair = PythonOperator(
        task_id='extrair_dados',
        python_callable=extrair_dados,
    )

    tarefa_limpar = PythonOperator(
        task_id='limpar_dados',
        python_callable=limpar_dados,
    )

    tarefa_transformar = PythonOperator(
        task_id='transformar_dados',
        python_callable=transformar_dados,
    )

    tarefa_salvar = PythonOperator(
        task_id='salvar_dados',
        python_callable=salvar_dados,
    )

    tarefa_extrair >> tarefa_limpar >> tarefa_transformar >> tarefa_salvar