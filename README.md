# 📊 Análise de Vendas da Loja

Este projeto foi desenvolvido como atividade prática do curso **Profissão: Desenvolvedor Full Stack Python** da EBAC.

## Objetivo

Realizar uma análise simples de vendas utilizando as bibliotecas **Pandas** e **Seaborn**, lendo dados de um arquivo CSV e apresentando os resultados no terminal e em um gráfico.

## Tecnologias utilizadas

- Python
- Pandas
- Seaborn
- Matplotlib

## Estrutura do projeto

```
loja-python/
├── analise_vendas.py
├── vendas.csv
├── requirements.txt
└── README.md
```

## Funcionalidades

- Leitura dos dados de um arquivo CSV.
- Exibição dos dados no terminal.
- Cálculo de:
  - Quantidade de produtos;
  - Total de vendas;
  - Média de vendas;
  - Produto mais vendido.
- Geração de gráfico de barras com as vendas por produto.

## Como executar

1. Clone este repositório:

```bash
git clone https://github.com/kaio-oliveira5/loja-python
```

2. Acesse a pasta do projeto:

```bash
cd loja-python
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute o projeto:

```bash
python analise_vendas.py
```

## Resultado esperado

Ao executar o programa serão exibidos:

- Os dados da loja;
- Um resumo das vendas;
- Um gráfico de barras com a quantidade de vendas de cada produto.
