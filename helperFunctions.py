# Precisa de imports aqui tb, mesmo tendo imports no .ipynb

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta


# ============================
# === Definição de funções ===
# ============================

def inspetor(df):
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
    