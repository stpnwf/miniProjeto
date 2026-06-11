import pandas as pd
import numpy as np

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