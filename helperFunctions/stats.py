import pandas as pd
import numpy as np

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