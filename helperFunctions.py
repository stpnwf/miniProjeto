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

def metrics(df):
    """
    Calcula e retorna métricas agregadas do dataset.
    """
    metrics = {}

    # Receita por mês
    byMonth = df.groupby("mes").agg(total=("revenue", "sum"), quantity=("quantity", "sum"),numSales = ("order_id", "count")).reset_index().sort_values("mes")
    metrics["por_mes"] = byMonth
        
    # Top 5 produtos por receita
    top5 = df.groupby("product_name")["revenue"].sum().sort_values(ascending=False).head(5).reset_index()
    metrics["top_produtos"] = top5

    # Receita por categoria
    byCat = df.groupby("category")["revenue"].sum().reset_index()
    metrics["por_categoria"] = byCat

    # Receita por subcategoria
    bySubCat = df.groupby("sub_category")["revenue"].sum().reset_index()
    metrics["por_subcategoria"] = bySubCat

    # Receita por região
    byRegion = df.groupby("region").agg(total=("revenue", "sum"),avg_price=("revenue", "mean")).reset_index().sort_values("total", ascending=False)
    metrics["por_regiao"] = byRegion

    # Receita por estado
    byState = df.groupby("state").agg(total=("revenue", "sum"),avg_price=("revenue", "mean")).reset_index().sort_values("total", ascending=False)
    metrics["por_estado"] = byState

    # Exibição
    for name, table in metrics.items():
        print(f"\n---=== {name.upper().replace('_', ' ')} ===---")
        print(table.to_string(index=False))
    
    #return metrics (faz dar print 2x no .ipynb)

def segmentation(df):
    """
    Segmenta clientes pelo total gasto usando groupby e lambda.
    """
    customers = df.groupby("customer_name")["revenue"].sum().reset_index()
    customers.columns = ["customers", "revenue"]
   
    # Classificação usando função lambda com condicionais
    clientes["segmento"] = clientes["revenue"].apply(lambda spenditure: "Ouro" if spenditure > 7000 else ("Prata" if gasto >= 3500 else "Bronze"))
    clientes = clientes.sort_values("revenue", ascending=False)

    # Print de info
    print("\n---=== SEGMENTAÇÃO DE CLIENTES ===---")
    print(clientes.head(10).to_string(index=False))
    print(f"\nDistribuição de segmentos:\n{clientes['segmento'].value_counts()}")
    
    return clientes

def stats(df):
    """
    Usa NumPy para calcular estatísticas sobre as receitas.
    """

    print("\n---=== ESTATÍSTICAS COM NUMPY ===---\n")

    # Converção coluna do DataFrame para array NumPy
    revenue = df["revenue"].to_numpy() 

    # Calculo mean, std, median, percentile, sum
    mean = np.mean(revenue)
    median = np.median(revenue)
    std = np.std(revenue)
    total = np.sum(revenue)

    Q1 = np.percentile(revenue, 25)
    Q3 = np.percentile(revenue, 75)

    # Print de info
    print(f"Receita média por venda: $ {mean:.2f}")
    print(f"Receita mediana por venda: $ {median:.2f}")
    print(f"Desvio padrão: $ {std:.2f}")
    print(f"Receita total: $ {total:.2f}")
    print(f"Percentil 25 (Q1): $ {Q1:.2f}")
    print(f"Percentil 75 (Q3): $ {Q3:.2f}")

    # Broadcasting: normalizar receitas entre 0 e 1
    normalizedRevenue = (revenue - revenue.min()) / (revenue.max() - revenue.min())
    print(f"\nReceitas normalizadas (primeiros 5): {normalizedRevenue[:5].round(4)}")

    # Operação vetorizada: identificar vendas acima da média sem loop
    aboveAVG = revenue[revenue > mean]
    print(f"\nVendas acima da média: {len(aboveAVG)} de {len(revenue)}")