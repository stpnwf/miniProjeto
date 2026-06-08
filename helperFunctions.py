# Precisa de imports aqui tb, mesmo tendo imports no .ipynb

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta


# ============================
# === Definição de funções ===
# ============================

def inspector(df):
    """
    Exibe informações básicas do DataFrame.
    """
    print("\n---=== INSPEÇÃO INICIAL DO DATASET ===---")
    print(f"\nShape: {df.shape}")
    print(f"\nColunas: {list(df.columns)}")
    print(f"\nTipos de dados:\n{df.dtypes}")
    print(f"\nValores nulos por coluna:\n{df.isnull().sum()}")
    print(f"\nSample:\n{df.sample(5)}")
    print(f"\nEstatísticas descritivas:\n{df.describe()}")


def colCleaner(df):
    """
    Limpa o nome das colunas removendo espaços no começo e fim
    transformando em tudo minusculo, e trocando espaços por underline.
    Foi necessário pra poder "sujar" o dataset.
    """
    df = df.copy() # variável local
    df.columns = (df.columns.str.strip().str.lower().str.replace(r"\s+", "_", regex=True))
    return df


def dataCleaner(df):
    """
    Limpa e trata o DataFrame.
    Retorna o DataFrame limpo e um relatório de limpeza.
    """
    sizeOG = len(df)
    report = {}

    # Remover linhas null
    nullDates = df["order_date"].isnull().sum()
    nullPrices = df["unit_price"].isnull().sum()
    report["Datas_nulas"] = nullDates
    report["Preços_nulos"] = nullPrices
    
    df = df.dropna(subset=["order_date", "unit_price"]) # só precisa checar order_date e unit_price, já q o null acontece sempre nas 3 colunas unit_price, revenue e profit sempre
    sizeFinal = len(df)
    
    # Deletar espaços extras
    colText = df.select_dtypes(include="object").columns # lista com nome das colunas q contem strings
    for col in colText:
        df[col] = df[col].str.strip() # limpa espaço no começo ou fim de palavras
    
    # Converter datas pra Datetime
    df["order_date"] = pd.to_datetime(df["order_date"], format="%m-%d-%y", errors="coerce")

    # Garantir tipos numéricos corretos
    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].astype(float)
    df["revenue"] = df["revenue"].astype(float)
    df["profit"] = df["profit"].astype(float)

    # Cálculo de linhas removidas
    report["Número_linhas_inicial"] = sizeOG
    report["Número_linhas_final"] = sizeFinal
    report["Total_linhas_deletadas"] = sizeOG - sizeFinal
    
    # Print de info
    print("\n---=== RELATÓRIO DE LIMPEZA ===---\n")
    for key, entry in report.items():
        print(f"{key}: {entry}")

    return df, report

def colCreator(df):
    """
    Cria colunas calculadas e derivadas a partir do dataset limpo.
    """

    # Nova Coluna receita
    #df["receita_total"] = df["quantity"] * df["unit_price"]
    # Já existe no df. Caso não seria feito assim ^^

    # Novas colunas de data
    df["mes"] = df["order_date"].dt.month
    df["mes_nome"] = df["order_date"].dt.strftime("%B")
    df["trimestre"] = df["order_date"].dt.quarter.apply(lambda q: f"Q{q}")
    df["ano"] = df["order_date"].dt.year

    # Nova coluna de classificação
    cond = [
        df["revenue"] < 230, # Q1
        (df["revenue"] >= 230) & (df["revenue"] < 880),
        df["revenue"] >= 880 # Q3
    ]

    label = ["Baixo Valor", "Médio Valor", "Alto Valor"]
    df["faixa_receita_item"] = np.select(cond, label, default="Não Classificado")
    
    # Print de info
    print("\n---=== COLUNAS DERIVADAS CRIADAS ===---")
    print(df[["revenue", "mes", "mes_nome", "trimestre", "ano", "faixa_receita_item"]].head())

    return df