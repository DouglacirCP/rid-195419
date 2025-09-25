import pandas as pd
from datetime import datetime

def process_bronze_to_silver():
    os.makedirs('data/prata', exist_ok=True)

    df = pd.read_csv('data/bronze/raw_data.csv')

    # Renomear colunas para padronizar
    df.columns = [col.strip().lower() for col in df.columns]

    # Remover registros com campos nulos
    df = df.dropna(subset=['name', 'email', 'date_of_birth'])

    # Validar e filtrar emails
    df = df[df['email'].apply(lambda x: '@' in x)]

    # Calcular idade
    df['date_of_birth'] = pd.to_datetime(df['date_of_birth'], format='%d/%m/%Y', errors='coerce')
    df['idade'] = df['date_of_birth'].apply(lambda x: datetime.now().year - x.year if pd.notnull(x) else None)

    df.to_csv('data/prata/usuarios_limpos.csv', index=False)
    print("✅ Dados limpos salvos na camada Prata.")