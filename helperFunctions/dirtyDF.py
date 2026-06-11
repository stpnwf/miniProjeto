import pandas as pd
import numpy as np
import random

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