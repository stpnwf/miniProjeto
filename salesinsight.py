#!/usr/bin/env python3

import os
import pandas as pd

from analizer import AnalisadorComProjecao

DATASET_PATH = "product_sales_dataset_final.csv"


def main():
    """
    Função principal: executa o pipeline completo do SalesInsight PY.
    """

    print("\n" + "=" * 60)
    print("SALESINSIGHT PY - Pipeline de Análise de Dados de Vendas")
    print("=" * 60)

    # Verifica se o dataset existe
    if not os.path.exists(DATASET_PATH):
        print(f"\n[ERRO] Dataset não encontrado: {DATASET_PATH}")
        print(f"Certifique-se de que '{DATASET_PATH}' está na pasta do projeto.")
        print(f"Visite: https://www.kaggle.com/datasets/yashyennewar/product-sales-dataset-2023-2024")
        return

    print(f"\n[INFO] Carregando dataset: {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH)

    (
        AnalisadorComProjecao(df, meses_projecao=3)
        .limpar()
        .transformar()
        .estatisticas()
        .analisar()
        .visualizar()
        .segmentar()
        .exportar()
        .projetar_tendencia()
        .exibir_projecao_detalhada()
        .resumo()
    )

    print("\n[CONCLUÍDO] Pipeline finalizado com sucesso!")


if __name__ == "__main__":
    main()