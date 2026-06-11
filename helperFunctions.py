# Precisa de imports aqui tb, mesmo tendo imports no .ipynb

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re
import json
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

def dirtyDF(df, func):
    """
    Aplica uma função de normalização aos nomes de coluna do DataFrame, 
    suja o dataframe e demonstra o uso de funções como argumentos 
    (higher-order function / callback).
    """

    df = func(df)

    # Adiciona NaN em 3% dos valores da coluna Order_Date
    df["order_date"] = [data if random.random() > 0.03 else np.nan for data in df["order_date"]]

    # Adiciona NaN em Unit_Price, Revenue e Profit 3% das vezes
    mask = np.random.random(len(df)) < 0.03
    df.loc[mask, ["unit_price", "revenue", "profit"]] = np.nan

    # Apenda um espaço em 2% dos valores da coluna State
    df["state"] = [estado + " " if random.random() < 0.02 else estado for estado in df["state"]]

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


def regexClean(df):
    """
    RF13 - Usa expressões regulares para limpeza de dados.
    """
    
    print("\n---=== LIMPEZA COM REGEX ===---")
    
    df = df.copy()
    
    # Limpar nomes de clientes
    df['customer_name'] = df['customer_name'].apply(
        lambda x: re.sub(r'[^a-zA-Z\s]', '', str(x)).strip()
    )
    
    # Limpar coluna 'state'
    df['state'] = df['state'].apply(
        lambda x: re.sub(r'[^a-zA-Z\s]', '', str(x)).strip()
    )
    
    # Remover espaços múltiplos
    df['product_name'] = df['product_name'].apply(
        lambda x: re.sub(r'\s+', ' ', str(x)).strip()
    )
    
    print("Limpeza com Regex aplicada com sucesso.")
    print(f"   Amostra de nomes limpos: {df['customer_name'].head(3).tolist()}")
    return df
    

def colCreator(df):
    """
    Cria colunas calculadas e derivadas a partir do dataset limpo.
    """

    # Nova Coluna receita
    #df["receita_total"] = df["quantity"] * df["unit_price"]
    # Já existe no df. Caso não seria feito assim ^^

    # Novas colunas de data
    df["ano"] = df["order_date"].dt.year    # requerimento do projeto
    df["mes"] = df["order_date"].dt.month   # requerimento do projeto
    df["trimestre"] = "Q" + df["order_date"].dt.quarter.astype(str)
    df["ano_mes"] = df["order_date"].dt.to_period("M").astype(str) # Dataset que usei tem 24 meses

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
    print(df[["revenue", "ano", "mes", "trimestre", "ano_mes", "faixa_receita_item"]].head())

    return df


def calcMetrics(df):
    """
    Calcula e retorna métricas agregadas do dataset.
    """
    metrics = {}

    # Receita por mês
    byYearMonth = df.groupby("ano_mes").agg(total=("revenue", "sum"), quantity=("quantity", "sum"),numSales = ("order_id", "count")).reset_index().sort_values("ano_mes")
    metrics["por_mes"] = byYearMonth

    # Receita por trimestre
    byQuarter = df.groupby(["ano", "trimestre"]).agg(total=("revenue", "sum"), quantity=("quantity", "sum"),numSales = ("order_id", "count")).reset_index()
    metrics["por_trimestre"] = byQuarter
    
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
    
    return metrics


def segmentation(df):
    """
    Segmenta clientes pelo total gasto usando groupby e lambda.
    """
    customers = df.groupby("customer_name")["revenue"].sum().reset_index()
    customers.columns = ["customers", "revenue"]
   
    # Classificação usando função lambda com condicionais
    customers["segmento"] = customers["revenue"].apply(lambda spenditure: "Ouro" if spenditure > 7000 else ("Prata" if spenditure >= 3500 else "Bronze"))
    customers = customers.sort_values("revenue", ascending=False)

    # Print de info
    print("\n---=== SEGMENTAÇÃO DE CLIENTES ===---")
    print(customers.head(10).to_string(index=False))
    print(f"\nDistribuição de segmentos:\n{customers['segmento'].value_counts()}")
    
    return customers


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


def visuals(df, metrics, output_dir="outputs/imgs"):
    """
    Gera e exporta visualizações dos dados de vendas.
    """

    # Cria pasta de saída se não existir
    os.makedirs(output_dir, exist_ok=True)

    # Configurações visuais globais
    sns.set_theme(style="whitegrid", palette="muted")
    plt.rcParams["figure.figsize"] = (12, 6)
    plt.rcParams["axes.titlesize"] = 14
    plt.rcParams["axes.labelsize"] = 12

  
    # Gráfico 1: Receita por mês
    fig, ax = plt.subplots()

    byYearMonth = metrics["por_mes"]

    ax.plot(
        byYearMonth["ano_mes"],
        byYearMonth["total"],
        marker="o",
        linewidth=2,
        color="#2196F3"
    )

    ax.fill_between(
        byYearMonth["ano_mes"],
        byYearMonth["total"],
        alpha=0.15,
        color="#2196F3"
    )

    ax.set_title("Receita Total por Mês (2023-24)")
    ax.set_xlabel("Ano-Mês")
    ax.set_ylabel("Receita Total Milhão ($)")
    plt.xticks(rotation=45)

    plt.tight_layout()

    path = os.path.join(output_dir, "vendas_por_mes.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Gráfico exportado: {path}")

    # Gráfico 2: Top 5 produtos
    fig, ax = plt.subplots()

    top = metrics["top_produtos"]

    sns.barplot(
        data=top,
        y="product_name",
        x="revenue",
        ax=ax,
        palette="Blues_d"
    )

    ax.set_title("Top 5 Produtos por Receita Total")
    ax.set_xlabel("Receita Total ($)")
    ax.set_ylabel("Produto")

    for container in ax.containers:
        ax.bar_label(container, fmt="$ %.0f", padding=5)

    plt.tight_layout()

    path = os.path.join(output_dir, "top_produtos.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Gráfico exportado: {path}")

    # Gráfico 3: Boxplot por região
    fig, ax = plt.subplots()

    sns.boxplot(
        data=df,
        x="region",
        y="revenue",
        ax=ax,
        palette="Set2"
    )

    ax.set_title("Distribuição de Receita por Transação - Por Região")
    ax.set_xlabel("Região")
    ax.set_ylabel("Receita por Venda ($)")
    plt.xticks(rotation=30)

    plt.tight_layout()

    path = os.path.join(output_dir, "distribuicao_regioes.png")
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Gráfico exportado: {path}")

    print("\n---=== VISUALIZAÇÕES GERADAS COM SUCESSO ===---")


def export2JSON(metrics, customers, df_clean, output_dir="outputs/reports"):
    """
    Exporta para JSON
    Exporta os principais resultados do pipeline.
    """
    os.makedirs(output_dir, exist_ok=True) # cria pasta caso ela não exista
    
    print("\n---=== EXPORTAÇÃO DE ARQUIVOS ===---\n")
    
    # 1. Exportar CSV - Métricas por mês
    path1 = f"{output_dir}/relatorio_por_mes.csv"
    metrics["por_mes"].to_csv(path1, index=False, encoding="utf-8-sig")
    print(f"CSV exportado: {path1}")
    
    # 2. Exportar CSV - Segmentação de clientes
    path2 = f"{output_dir}/segmentacao_clientes.csv"
    customers.to_csv(path2, index=False, encoding="utf-8-sig")
    print(f"CSV exportado: {path2}")
    
    # 3. Exportar JSON
    path_json = f"{output_dir}/estatisticas_gerais.json"
    
    stats_json = {
        "projeto": "SalesInsight PY",
        "data_geracao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_registros_processados": len(df_clean),
        "receita_total": float(df_clean["revenue"].sum()),
        "receita_media_por_venda": float(df_clean["revenue"].mean()),
        "numero_clientes": len(customers),
        "top_cliente": customers.iloc[0]["customers"],
        "top_cliente_receita": float(customers.iloc[0]["revenue"]),
        "mes_com_maior_receita": metrics["por_mes"].loc[metrics["por_mes"]["total"].idxmax(), "ano_mes"]
    }
    
    with open(path_json, "w", encoding="utf-8") as f:
        json.dump(stats_json, f, indent=4, ensure_ascii=False)
    
    print(f"JSON exportado: {path_json}")
    
    # 4. Importar e ler arquivos de JSON
    with open(path_json, "r", encoding="utf-8") as f:
        readData = json.load(f)
    print(f"JSON lido: Receita Total = ${readData['receita_total']:,.2f}")
    
    return True