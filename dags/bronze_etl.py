import os
import shutil

def upload_raw_data_to_bronze():
    origem = r'C:\Users\Douglacir\OneDrive\Documentos\Data Analytics\DNC\Matéria 9 - Engenharia de Dados\Desafio\raw_data.csv'
    destino = 'data/bronze/raw_data.csv'

    os.makedirs('data/bronze', exist_ok=True)
    shutil.copy(origem, destino)

    print("✅ Arquivo raw_data.csv copiado da origem local para a camada Bronze.")