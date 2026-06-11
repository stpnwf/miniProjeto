import pandas as pd
import numpy as np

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