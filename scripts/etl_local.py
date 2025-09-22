import pandas as pd
import glob
import os

loc_path = os.path.join('src', 'data', 'raw')
dfs = []

# Leitura dos arquivos CSV
df_files = glob.glob(os.path.join(loc_path, '*.xlsx'))

if not df_files:
    print('Nenhuma informação')
else:
    for file in df_files:
        df_file = pd.read_excel(file)

        # Extração de parâmetros UTM
        df_file['campanha'] = df_file['url_origem'].str.extract(r'utm_campaign=([^&]+)')
        df_file['origem'] = df_file['url_origem'].str.extract(r'utm_source=([^&]+)')

        # Criação de alerta
        df_file['alerta'] = df_file['valor'].apply(lambda x: 'SIM' if x > 10000 else 'NÃO')

        # Enriquecimento adicional
        df_file['faixa_valor'] = pd.cut(df_file['valor'], bins=[0, 5000, 10000, 15000, 20000],
                                        labels=['Baixo', 'Médio', 'Alto', 'Muito Alto'])
        df_file['dia_semana'] = pd.to_datetime(df_file['data']).dt.day_name()

        dfs.append(df_file)

    # Concatenar todos os arquivos tratados
    df_gold = pd.concat(dfs, ignore_index=True)

    # Exportar para Excel
    output_file = os.path.join('src', 'data', 'processed', 'curated.xlsx')
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    df_gold.to_excel(writer, index=False)
    writer.close()
