def process_silver_to_gold():
    os.makedirs('data/ouro', exist_ok=True)

    df = pd.read_csv('data/prata/usuarios_limpos.csv')

    # Criar faixas etárias
    bins = [0, 10, 20, 30, 40, 50, 60, 100]
    labels = ['0-10', '11-20', '21-30', '31-40', '41-50', '51-60', '61+']
    df['faixa_etaria'] = pd.cut(df['idade'], bins=bins, labels=labels, right=False)

    # Agregar por faixa etária e status
    df['subscription_status'] = df['subscription_status'].fillna('unknown')
    agregados = df.groupby(['faixa_etaria', 'subscription_status']).size().reset_index(name='quantidade')

    agregados.to_csv('data/ouro/usuarios_agrupados.csv', index=False)
    print("🏆 Dados transformados salvos na camada Ouro.")