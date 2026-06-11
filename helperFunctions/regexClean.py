import pandas as pd
import numpy as np
import re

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