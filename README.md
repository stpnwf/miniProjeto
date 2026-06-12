# SalesInsight PY

## Sobre o Projeto

O **SalesInsight PY** é um pipeline completo de análise e visualização de dados de vendas desenvolvido em Python como parte do Módulo 01 da disciplina de IA para Análise Preditiva.

O projeto realiza todo o processo de análise de dados, desde a leitura e inspeção do dataset até a geração de métricas, segmentação de clientes, visualizações e exportação de relatórios.

Durante a execução, o sistema:

- Lê um dataset de vendas em formato CSV;
- Inspeciona e descreve os dados;
- Simula problemas de qualidade para fins de demonstração;
- Limpa e trata inconsistências;
- Cria colunas derivadas para análise;
- Calcula métricas agregadas utilizando Pandas;
- Segmenta clientes por nível de gasto;
- Gera visualizações com Matplotlib e Seaborn;
- Exporta relatórios em CSV e JSON;
- Realiza projeções simples de tendência utilizando herança entre classes.


> ⚠️ A função `inspector(df)` foi movida para o notebook (`miniProjeto.ipynb`) por motivos didáticos, sendo utilizada apenas para exploração inicial dos dados fora do pipeline principal.

---

## Dataset Utilizado

Foi utilizado o dataset público:

**Product Sales Dataset 2023–2024**

Fonte:

https://www.kaggle.com/datasets/yashyennewar/product-sales-dataset-2023-2024

O dataset contém informações sobre:

- Pedidos
- Clientes
- Produtos
- Categorias
- Regiões
- Quantidade vendida
- Receita
- Lucro

---

## Objetivo

O objetivo deste projeto é praticar e consolidar os principais conceitos estudados durante o módulo:

- Lógica de programação com Python
- Variáveis, tipos de dados e operadores
- Estruturas condicionais e de repetição
- Funções e modularização
- Funções lambda
- Funções de ordem superior
- Leitura e escrita de arquivos CSV e JSON
- Manipulação de datas com datetime
- Expressões regulares com o módulo re
- Pandas para análise de dados
- NumPy para cálculos estatísticos
- Matplotlib e Seaborn para visualização
- Programação orientada a objetos
- Classes, atributos, métodos e herança
- Organização de projetos com Git e GitHub

---

## Funcionalidades Implementadas

### RF01 – Carregar Dataset

- Leitura de arquivo CSV utilizando Pandas.
- Verificação da existência do arquivo antes da execução.

### RF02 – Inspecionar e Descrever os Dados

Função:

```python
inspector(df)
```

Exibe:

- Shape do DataFrame
- Lista de colunas
- Tipos de dados
- Quantidade de valores nulos
- Amostra dos registros
- Estatísticas descritivas

---

### RF03 – Limpar e Tratar os Dados

Funções:

```python
colCleaner()
dirtyDF()
dataCleaner()
regexClean()
```

Operações realizadas:

- Normalização dos nomes das colunas
- Inserção controlada de inconsistências para testes (requerimento do mini projeto)
- Remoção de registros nulos
- Conversão da coluna de datas para datetime
- Remoção de espaços extras em strings
- Limpeza de dados textuais com expressões regulares
- Geração de relatório de limpeza

---

### RF04 – Criar Colunas Derivadas

Função:

```python
colCreator()
```

Colunas criadas:

- `ano`
- `mes`
- `trimestre`
- `ano_mes`
- `faixa_receita_item`

Classificação da receita:

- Baixo Valor
- Médio Valor
- Alto Valor

---

### RF05 – Calcular Métricas Agregadas

Função:

```python
calcMetrics()
```

Métricas calculadas:

- Receita total por mês
- Quantidade vendida por mês
- Número de vendas por mês
- Top 5 produtos por receita
- Receita por categoria
- Receita por subcategoria
- Receita por região
- Receita por estado

---

### RF06 – Segmentar Clientes por Nível de Gasto

Função:

```python
segmentation()
```

Utiliza função lambda para classificar clientes em:

| Segmento | Critério |
|-----------|-----------|
| Bronze | Receita < 3500 |
| Prata | Receita entre 3500 e 7000 |
| Ouro | Receita > 7000 |

Esses valores foram escolhidos pois eram os Q1 e Q3 dos valores e melhor se enquadravam com o dataset.

---

### RF07 – Estatísticas com NumPy

Função implementada:

```python
stats()
```

Demonstra:

- Conversão de DataFrame para array NumPy
- Operações vetorizadas
- Broadcasting
- Média (`mean`)
- Mediana (`median`)
- Desvio padrão (`std`)
- Soma (`sum`)
- Percentis (`percentile`)

---

### RF08 – Visualizações

Função:

```python
visuals()
```

Gráficos gerados:

#### Receita por Mês

Arquivo:

```text
outputs/imgs/vendas_por_mes.png
```

#### Top 5 Produtos por Receita

Arquivo:

```text
outputs/imgs/top_produtos.png
```

#### Distribuição de Receita por Região

Arquivo:

```text
outputs/imgs/distribuicao_regioes.png
```

Todos os gráficos são exportados automaticamente em formato PNG.

---

### RF09 – Classe para o Pipeline

Classe principal:

```python
AnalisadorDeVendas
```

Responsável pelas etapas de:

- Limpeza
- Transformação
- Análise
- Visualização
- Segmentação
- Resumo executivo

---

### RF10 – Herança

Classe derivada:

```python
AnalisadorComProjecao
```

Herda de:

```python
AnalisadorDeVendas
```

Funcionalidades adicionais:

- Exportação de relatórios
- Projeção simples de tendência
- Exibição detalhada das projeções

---

### RF11 – Lambda e Funções de Ordem Superior

Função lambda utilizada em:

```python
segmentation()
```

Função de ordem superior utilizada em:

```python
dirtyDF(df, func)
```

Recebendo:

```python
colCleaner
```

como parâmetro.

---

### RF12 – Leitura e Escrita de Arquivos

Leitura:

- CSV

Exportação:

- CSV
- JSON

Arquivos gerados:

```text
outputs/reports/relatorio_por_mes.csv
outputs/reports/segmentacao_clientes.csv
outputs/reports/estatisticas_gerais.json
```

---

### RF13 – Expressões Regulares

Função:

```python
regexClean()
```

Utiliza o módulo:

```python
re
```

Para:

- Limpeza de nomes de clientes
- Limpeza da coluna de estados
- Correção de espaços duplicados

---

### RF14 – Pipeline Completo

Arquivo principal:

```text
salesinsight.py
```

Executa automaticamente todas as etapas do pipeline através da classe:

```python
AnalisadorComProjecao
```

---

## Estrutura do Projeto

```text
salesinsight-py/
│
├── salesinsight.py
├── analizer.py
├── miniProjeto.ipynb
├── product_sales_dataset_final.csv
├── requirements.txt
├── README.md
│
├── helperFunctions/
│   ├── calcMetrics.py
│   ├── colCleaner.py
│   ├── colCreator.py
│   ├── dataCleaner.py
│   ├── dirtyDF.py
│   ├── export2JSON.py
│   ├── inspector.py
│   ├── regexClean.py
│   ├── segmentation.py
│   ├── stats.py
│   ├── visuals.py
│   └── __init__.py
│
├── kanban/
│   ├── kanban1.png
│   └── kanban2.png
│
├── outputs/
│   ├── imgs/
│   └── reports/
│
└── __pycache__/
```

---

## Como Executar

### Instalar Dependências

```bash
pip install -r requirements.txt
```

### Executar o Projeto

Se o arquivo possuir permissão de execução:

```bash
./salesinsight.py
```

Ou:

```bash
python salesinsight.py
```

Caso não possua, execute o abaixo primeiro:

```bash
chmod +x salesinsight.py
```
---

Já para inspecionar o dataset, abra o arquivo `miniProjeto.ipynb`.


## Exemplo de Pipeline

```python
AnalisadorComProjecao(df)
    .limpar()
    .transformar()
    .analisar()
    .visualizar()
    .segmentar()
    .exportar()
    .projetar_tendencia()
    .exibir_projecao_detalhada()
    .resumo()
```

---

## Tecnologias Utilizadas

- Python 3.10+
- Pandas
- NumPy
- Matplotlib
- Seaborn
- datetime
- json
- re
- os
- random

---

## Possíveis Melhorias Futuras

- Automatização e Integração com banco de dados
- Exportação de relatórios em PDF e Dashboard interativo
- Modelos de previsão mais avançados

---

## Organização do Projeto

O desenvolvimento foi organizado utilizando:

- Kanban para gerenciamento de tarefas
- Git para versionamento
- Branches temáticas por funcionalidade
- Commits descritivos e frequentes

---

## Vídeo de Demonstração

Link:

```text
https://drive.google.com/file/d/17epuX5gxcsKmyg3PjuYy-NgVwDo5ZUBt/view?usp=sharing
```

---

## Autor

```text
Arturo Cardoni
```