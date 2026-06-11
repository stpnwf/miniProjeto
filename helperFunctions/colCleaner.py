import pandas as pd
import numpy as np

def colCleaner(df):
    """
    Limpa o nome das colunas removendo espaços no começo e fim
    transformando em tudo minusculo, e trocando espaços por underline.
    Foi necessário pra poder "sujar" o dataset.
    """
    df = df.copy() # variável local
    df.columns = (df.columns.str.strip().str.lower().str.replace(r"\s+", "_", regex=True))
    return df