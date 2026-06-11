import pandas as pd
import numpy as np
import os
import json
from datetime import datetime, timedelta

def export2JSON(metrics, customers, df_clean, output_dir="outputs/reports"):
    """
    Exporta para JSON
    Exporta os principais resultados do pipeline.
    """
    os.makedirs(output_dir, exist_ok=True) # cria pasta caso ela não exista
    
    print("\n---=== EXPORTAÇÃO DE ARQUIVOS ===---\n")
    
    # 1. Exportar CSV - Métricas por mês
    path1 = f"{output_dir}/relatorio_por_mes.csv"
    metrics["por_mes"].to_csv(path1, index=False, encoding="utf-8-sig")
    print(f"CSV exportado: {path1}")
    
    # 2. Exportar CSV - Segmentação de clientes
    path2 = f"{output_dir}/segmentacao_clientes.csv"
    customers.to_csv(path2, index=False, encoding="utf-8-sig")
    print(f"CSV exportado: {path2}")
    
    # 3. Exportar JSON
    path_json = f"{output_dir}/estatisticas_gerais.json"
    
    stats_json = {
        "projeto": "SalesInsight PY",
        "data_geracao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_registros_processados": len(df_clean),
        "receita_total": float(df_clean["revenue"].sum()),
        "receita_media_por_venda": float(df_clean["revenue"].mean()),
        "numero_clientes": len(customers),
        "top_cliente": customers.iloc[0]["customers"],
        "top_cliente_receita": float(customers.iloc[0]["revenue"]),
        "mes_com_maior_receita": metrics["por_mes"].loc[metrics["por_mes"]["total"].idxmax(), "ano_mes"]
    }
    
    with open(path_json, "w", encoding="utf-8") as f:
        json.dump(stats_json, f, indent=4, ensure_ascii=False)
    
    print(f"JSON exportado: {path_json}")
    
    # 4. Importar e ler arquivos de JSON
    with open(path_json, "r", encoding="utf-8") as f:
        readData = json.load(f)
    print(f"JSON lido: Receita Total = ${readData['receita_total']:,.2f}")
    
    return True