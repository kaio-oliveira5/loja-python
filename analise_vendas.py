import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

print("=== Análise de Vendas da Loja ===")

#Ler o arquivo csv

df = pd.read_csv("vendas.csv")

print("\nDados da loja:")
print(df)

print("\nResumo das vendas:")

print(f"Quantidade de produtos: {len(df)}")
print(f"Total de vendas: {df['Vendas'].sum()}")
print(f"Média de vendas: {df['Vendas'].mean():.2f}")

# Criar gráfico de barras 
sns.set_theme(style="whitegrid")

grafico = sns.barplot(
    data=df,
    x="Produto",
    y="Vendas"
)

grafico.set_title("Vendas por Produtos")
grafico.set_xlabel("Produto")
grafico.set_ylabel("Quantidade de Vendas")

plt.tight_layout()
plt.show()