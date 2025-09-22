import pandas as pd
import random
import os
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
Faker.seed(42)

# Parâmetros
num_rows = 600
start_id = 1001
start_date = datetime(2025, 9, 1)
end_date = datetime(2025, 10, 31)
utm_campaigns = ['promo_setembro', 'promo_outubro', 'blackfriday', 'retargeting']
utm_sources = ['facebook', 'google', 'email', 'instagram', 'tiktok']
canais = ['Facebook', 'Google', 'Email', 'Instagram', 'TikTok']

# Função para gerar datas aleatórias
def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

# Geração dos dados
data = []
for i in range(num_rows):
    id_venda = start_id + i
    valor = round(random.uniform(500, 20000), 2)
    data_venda = random_date(start_date, end_date).strftime('%Y-%m-%d')
    campanha = random.choice(utm_campaigns)
    origem = random.choice(utm_sources)
    canal = origem.capitalize()
    url = f"https://site.com/?utm_campaign={campanha}&utm_source={origem}"
    data.append([id_venda, valor, data_venda, url, canal])

# Criação do DataFrame
df = pd.DataFrame(data, columns=['id_venda', 'valor', 'data', 'url_origem', 'canal'])

# Caminho de saída
output_file = os.path.join('src', 'data', 'raw', 'vendas_2025_simulado.xlsx')

# Exportar para Excel
writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
df.to_excel(writer, index=False)
writer.close()