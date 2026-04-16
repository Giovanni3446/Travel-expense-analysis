import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

# CONFIGURAÇÕES DE EXIBIÇÃO
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', '{:.2f}'.format)

# LEITURA DE DADOS
caminho_dados = r'D:\Projeto\2026_20260329_Viagens\2026_Viagem.csv'

df_viagens = pd.read_csv(
    caminho_dados,
    encoding='windows-1252',
    sep=';',
    decimal=','
)

# LIMPEZA E TRATAMENTO
df_viagens.columns = df_viagens.columns.str.strip()
df_viagens['Cargo'] = df_viagens['Cargo'].str.strip().fillna('NÃO IDENTIFICADO')

df_viagens['Período - Data de início'] = pd.to_datetime(df_viagens['Período - Data de início'], format='%d/%m/%Y', errors='coerce')
df_viagens['Período - Data de fim'] = pd.to_datetime(df_viagens['Período - Data de fim'], format='%d/%m/%Y', errors='coerce')

# CÁLCULOS
cols_gastos = ['Valor diárias', 'Valor passagens', 'Valor outros gastos']
df_viagens[cols_gastos] = df_viagens[cols_gastos].fillna(0)
df_viagens['Despesas'] = df_viagens[cols_gastos].sum(axis=1)

df_viagens['Dias de viagem'] = (df_viagens['Período - Data de fim'] - df_viagens['Período - Data de início']).dt.days
df_viagens['Dias de viagem'] = df_viagens['Dias de viagem'].apply(lambda x: 1 if x <= 0 else x)

df_viagens['Custo por dia'] = df_viagens['Despesas'] / df_viagens['Dias de viagem']

# CONSOLIDAÇÃO POR CARGO
df_cargo = (
    df_viagens
    .groupby('Cargo')
    .agg(
        total_gasto=('Despesas', 'sum'),
        media_gasto=('Despesas', 'mean'),
        total_viagens=('Despesas', 'count'),
        custo_medio_dia=('Custo por dia', 'mean')
    )
    .reset_index()
    .sort_values(by='total_gasto', ascending=False)
)

# VISUALIZAÇÃO
cor_fundo = "#353536"
cor_texto = "#FFFFFF"
cor_grade = "#555555"

# Gráfico 1
fig1, ax1 = plt.subplots(figsize=(12, 6))
top_gastos = df_cargo.head(10)
bars1 = ax1.barh(top_gastos['Cargo'], top_gastos['total_gasto'], color='#2c7fb8')

fig1.patch.set_facecolor(cor_fundo)
ax1.set_facecolor(cor_fundo)
ax1.invert_yaxis()

ax1.bar_label(bars1, padding=5, fmt='R$ {:,.0f}', color=cor_texto)
ax1.set_title('Top 10 Cargos com Maior Gasto Total', color=cor_texto, fontsize=14, pad=20)
ax1.xaxis.set_major_formatter(mtick.StrMethodFormatter('R$ {x:,.0f}'))
ax1.tick_params(axis='both', colors=cor_texto)
ax1.grid(axis='x', linestyle='--', alpha=0.3, color=cor_grade)

# Gráfico 2
fig2, ax2 = plt.subplots(figsize=(12, 6))
top_custo = df_cargo.sort_values(by='custo_medio_dia', ascending=False).head(10)
bars2 = ax2.barh(top_custo['Cargo'], top_custo['custo_medio_dia'], color='#27ae60')

fig2.patch.set_facecolor(cor_fundo)
ax2.set_facecolor(cor_fundo)
ax2.invert_yaxis()

ax2.bar_label(bars2, padding=5, fmt='R$ {:,.2f}', color=cor_texto)
ax2.set_title('Top 10 Cargos com Maior Custo Médio por Dia', color=cor_texto, fontsize=14, pad=20)
ax2.xaxis.set_major_formatter(mtick.StrMethodFormatter('R$ {x:,.0f}'))
ax2.tick_params(axis='both', colors=cor_texto)
ax2.grid(axis='x', linestyle='--', alpha=0.3, color=cor_grade)

# Gráfico 3
fig3, ax3 = plt.subplots(figsize=(10, 6))
ax3.scatter(df_viagens['Dias de viagem'], df_viagens['Despesas'], alpha=0.6, color='#2c7fb8', edgecolors='w')

fig3.patch.set_facecolor(cor_fundo)
ax3.set_facecolor(cor_fundo)
ax3.set_title('Relação: Duração da Viagem vs Despesa Total', color=cor_texto, fontsize=14)
ax3.set_xlabel('Dias de viagem', color=cor_texto)
ax3.set_ylabel('Despesas (R$)', color=cor_texto)
ax3.yaxis.set_major_formatter(mtick.StrMethodFormatter('R$ {x:,.0f}'))
ax3.tick_params(axis='both', colors=cor_texto)
ax3.grid(alpha=0.2, color=cor_grade)

plt.tight_layout()
plt.show()

# INDICADORES NO CONSOLE
print('\n' + '='*40)
print('         RELATÓRIO DE VIAGENS')
print('='*40)
print(f'Gasto Total:      R$ {df_viagens["Despesas"].sum():>12,.2f}')
print(f'Média por Viagem: R$ {df_viagens["Despesas"].mean():>12,.2f}')
print(f'Maior Despesa:    R$ {df_viagens["Despesas"].max():>12,.2f}')
print('='*40)