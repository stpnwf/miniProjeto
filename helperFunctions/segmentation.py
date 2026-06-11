import pandas as pd
import numpy as np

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