import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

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
    print(f"\nGráfico exportado: {path}")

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
    print(f"\nGráfico exportado: {path}")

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
    print(f"\nGráfico exportado: {path}")

    print("\n---=== VISUALIZAÇÕES GERADAS COM SUCESSO ===---\n")