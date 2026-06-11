import pandas as pd
import numpy as np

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