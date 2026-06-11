import numpy as np

from helperFunctions.calcMetrics import *
from helperFunctions.colCleaner import *
from helperFunctions.colCreator import *
from helperFunctions.dataCleaner import *
from helperFunctions.dirtyDF import *
from helperFunctions.export2JSON import *
from helperFunctions.inspector import *
from helperFunctions.regexClean import *
from helperFunctions.segmentation import *
from helperFunctions.stats import *
from helperFunctions.visuals import *

class AnalisadorDeVendas:
    """
    Classe que encapsula o pipeline de análise de vendas.
    """

    def __init__(self, df):
        self.df_raw = df
        self.df_clean = None
        self.metrics = {}
        self.cleaning_report = {}
        self.customers = None

    # =================
    # ETAPA 1 - LIMPEZA
    # =================
    def limpar(self):
        df = colCleaner(self.df_raw.copy())       # normalizar nome das colunas
        df = dirtyDF(df, colCleaner)              # sujar os dados
        
        self.df_clean, self.cleaning_report = dataCleaner(df)   # limpeza
        self.df_clean = regexClean(self.df_clean)
        
        return self

    # =======================
    # ETAPA 2 - TRANSFORMAÇÃO
    # =======================
    def transformar(self):
        self.df_clean = colCreator(self.df_clean)
        return self

    # ======================
    # ETAPA 3 - ESTATSTICAS
    # ======================

    def estatisticas(self):
        stats(self.df_clean)
        return self

    # ==================
    # ETAPA 4 - MÉTRICAS
    # ==================
    def analisar(self):
        self.metrics = calcMetrics(self.df_clean)
        return self

    # ======================
    # ETAPA 4 - VISUALIZAÇÃO
    # ======================
    def visualizar(self):
        visuals(self.df_clean, self.metrics)
        return self

    # =====================
    # ETAPA 6 - SEGMENTAÇÃO
    # =====================
    def segmentar(self):
        self.customers = segmentation(self.df_clean)
        return self
    
    # ============
    # RESUMO FINAL
    # ============
    def resumo(self):
        print("\n" + "="*50)
        print("RESUMO EXECUTIVO")
        print("="*50)

        print(f"Registros iniciais: {len(self.df_raw)}")
        print(f"Registros finais: {len(self.df_clean)}")

        total_revenue = self.df_clean["revenue"].sum()
        print(f"Receita total: $ {total_revenue:,.2f}")

        if self.customers is not None:
            top = self.customers.iloc[0]
            print(f"Top cliente: {top['customers']} ({top['revenue']:,.2f})")

        print("="*50)

        return self


class AnalisadorComProjecao(AnalisadorDeVendas):
    """
    Extensão do AnalisadorDeVendas com projeção simples de tendência.
    """

    def __init__(self, df, meses_projecao=3):
        super().__init__(df)
        self.meses_projecao = meses_projecao
        self.projecoes = []

    def exportar(self, output_dir="outputs/reports"):
        export2JSON(self.metrics, self.customers, self.df_clean, output_dir)
        return self
    
    def projetar_tendencia(self):
        """
        Projeta receita futura usando média móvel simples.
        """

        if not self.metrics or "por_mes" not in self.metrics:
            print("[AVISO] Rode .analisar() antes de projetar.")
            return self

        por_mes = self.metrics["por_mes"].sort_values("ano_mes")

        receitas = por_mes["total"].to_numpy()

        # últimos 3 meses
        ultimos_3 = receitas[-3:]
        media_movel = np.mean(ultimos_3)
        tendencia = np.std(ultimos_3) * 0.1

        ultimo_mes = len(por_mes)

        print("\n=== PROJEÇÃO DE TENDÊNCIA ===")
        print(f"Base (média 3 meses): R$ {media_movel:,.2f}")

        self.projecoes = []

        for i in range(1, self.meses_projecao + 1):
            receita_proj = media_movel + (tendencia * i)

            self.projecoes.append({
                "mes": ultimo_mes + i,
                "receita_projetada": round(receita_proj, 2)
            })

            print(f"Mês {ultimo_mes + i}: R$ {receita_proj:,.2f}")

        return self

    def exibir_projecao_detalhada(self):
        if not self.projecoes:
            print("[AVISO] Rode .projetar_tendencia() primeiro.")
            return self

        print("\n=== DETALHE PROJEÇÕES ===")
        for p in self.projecoes:
            print(f"Mês {p['mes']}: R$ {p['receita_projetada']:,.2f}")

        return self