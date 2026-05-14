# ============================================================
# PROJETO: ANÁLISE DE COTAÇÕES COM API
# ============================================================


# ============================================================
# 1. IMPORTAÇÃO DE BIBLIOTECAS
# ============================================================

import os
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

variacao_moedas = (
    df.sort_values(
        by="pctChange",
        ascending=False
    )
)

# ============================================================
# 6. FILTRO DOS DADOS
# ============================================================

# Remove o Bitcoin da visualização
# para evitar distorção na escala do gráfico
df_sem_btc = df[df["code"] != "BTC"]


# ============================================================
# 7. VISUALIZAÇÃO DOS DADOS
# ============================================================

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


# ============================================================
# 8. EXPORTAÇÃO DO GRÁFICO
# ============================================================

plt.savefig(
    "graficos/cotacao_moedas_sem_btc.png",
    dpi=300
)

plt.close()


# ============================================================
# 9. VALIDAÇÃO FINAL
# ============================================================

# print(df_sem_btc.info())

print(
    variacao_moedas[
        [
            "code",
            "bid",
            "pctChange"
        ]
    ]
)