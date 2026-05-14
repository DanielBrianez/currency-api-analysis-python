# ============================================================
# PROJETO: ANÁLISE DE COTAÇÕES COM API
# ============================================================


# ============================================================
# 1. IMPORTAÇÃO DE BIBLIOTECAS
# ============================================================

import os
import sqlite3

import requests
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 2. CONFIGURAÇÃO DO PROJETO
# ============================================================

url = (
    "https://economia.awesomeapi.com.br/"
    "json/last/USD-BRL,EUR-BRL,BTC-BRL"
)

os.makedirs(
    "graficos",
    exist_ok=True
)

conexao = sqlite3.connect(
    "currency_quotes.db"
)


# ============================================================
# 3. CONSUMO DA API
# ============================================================

response = requests.get(url)

dados = response.json()


# ============================================================
# 4. NORMALIZAÇÃO DOS DADOS
# ============================================================

moedas = list(dados.values())

df = pd.DataFrame(moedas)


# ============================================================
# 5. TRATAMENTO E CONVERSÃO DE DADOS
# ============================================================

colunas_numericas = [
    "high",
    "low",
    "bid",
    "ask",
    "pctChange"
]

for coluna in colunas_numericas:
    df[coluna] = pd.to_numeric(
        df[coluna],
        errors="coerce"
    )

df["create_date"] = pd.to_datetime(
    df["create_date"]
)


# ============================================================
# 6. ARMAZENAMENTO DOS DADOS
# ============================================================

df.to_sql(
    "currency_quotes",
    conexao,
    if_exists="append",
    index=False
)


# ============================================================
# 7. CONSULTA E TRATAMENTO DO HISTÓRICO
# ============================================================

historico = pd.read_sql_query(
    "SELECT * FROM currency_quotes",
    conexao
)

historico["create_date"] = pd.to_datetime(
    historico["create_date"]
)

historico["bid"] = pd.to_numeric(
    historico["bid"],
    errors="coerce"
)


# ============================================================
# 8. ANÁLISE DOS DADOS
# ============================================================

variacao_moedas = (
    df.sort_values(
        by="pctChange",
        ascending=False
    )
)

df_sem_btc = df[df["code"] != "BTC"]

historico_usd = historico[
    historico["code"] == "USD"
]


# ============================================================
# 9. VISUALIZAÇÃO DOS DADOS
# ============================================================

# ------------------------------------------------------------
# GRÁFICO: COTAÇÃO DAS MOEDAS
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    df_sem_btc["code"],
    df_sem_btc["bid"]
)

plt.title(
    "Cotação Atual das Moedas",
    fontsize=16
)

plt.xlabel(
    "Moeda",
    fontsize=12
)

plt.ylabel(
    "Valor em BRL",
    fontsize=12
)

plt.tight_layout()

plt.savefig(
    "graficos/cotacao_moedas_sem_btc.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# GRÁFICO: VARIAÇÃO PERCENTUAL
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    variacao_moedas["code"],
    variacao_moedas["pctChange"]
)

plt.title(
    "Variação Percentual das Moedas",
    fontsize=16
)

plt.xlabel(
    "Moeda",
    fontsize=12
)

plt.ylabel(
    "Variação (%)",
    fontsize=12
)

plt.tight_layout()

plt.savefig(
    "graficos/variacao_moedas.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# GRÁFICO: HISTÓRICO DA COTAÇÃO DO DÓLAR
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.plot(
    historico_usd["create_date"],
    historico_usd["bid"],
    marker="o"
)

plt.title(
    "Histórico da Cotação do Dólar",
    fontsize=16
)

plt.xlabel(
    "Data",
    fontsize=12
)

plt.ylabel(
    "Valor em BRL",
    fontsize=12
)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "graficos/historico_dolar.png",
    dpi=300
)

plt.close()


# ============================================================
# 10. VALIDAÇÃO FINAL
# ============================================================

# print(
#     variacao_moedas[
#         [
#             "code",
#             "bid",
#             "pctChange"
#         ]
#     ]
# )


maior_variacao = variacao_moedas.iloc[0]
menor_variacao = variacao_moedas.iloc[-1]

relatorio = f"""
    ======================================
    RELATÓRIO DE COTAÇÕES
    ======================================

    Maior valorização:
    {maior_variacao['code']} -> {maior_variacao['pctChange']:.2f}%

    Maior queda:
    {menor_variacao['code']} -> {menor_variacao['pctChange']:.2f}%

    ======================================
    """

print(relatorio)

with open(
    "relatorio_cotacoes.txt", 
    "w", 
    encoding="utf-8"
    ) as arquivo:
    
    arquivo.write(relatorio)

# ============================================================
# 11. ENCERRAMENTO DA CONEXÃO
# ============================================================

conexao.close()