# Etapa 3 - Análise exploratória e gráficos com Plotly
import pandas as pd
import plotly.express as px

dados = pd.read_csv("clientes_tratados.csv")
dados["Data de Cadastro"] = pd.to_datetime(dados["Data de Cadastro"])

# 1. Quantidade de clientes por estado
clientes_estado = dados.groupby("Estado").size().reset_index(name="Quantidade")
fig1 = px.bar(clientes_estado, x="Estado", y="Quantidade",
              title="Quantidade de clientes por estado",
              labels={"Estado": "Estado", "Quantidade": "Clientes"})
fig1.show()

# 2. Gasto mensal por gênero
gasto_genero = dados.groupby("Gênero")["Gasto Mensal"].sum().reset_index()
fig2 = px.bar(gasto_genero, x="Gênero", y="Gasto Mensal",
              title="Soma dos gastos mensais por gênero",
              labels={"Gênero": "Gênero", "Gasto Mensal": "Gasto mensal (R$)"})
fig2.show()

# 3. Distribuição das idades
fig3 = px.histogram(dados, x="Idade", nbins=10,
                    title="Distribuição da idade dos clientes",
                    labels={"Idade": "Idade", "count": "Quantidade de clientes"})
fig3.show()

# 4. Relação entre idade e gasto mensal
fig4 = px.scatter(dados, x="Idade", y="Gasto Mensal", color="Gênero",
                  title="Relação entre idade e gasto mensal",
                  labels={"Idade": "Idade", "Gasto Mensal": "Gasto mensal (R$)",
                          "Gênero": "Gênero"})
fig4.show()

# Resumo simples para apoiar a interpretação
print("Total de clientes:", len(dados))
print("Idade média:", round(dados["Idade"].mean(), 1))
print("Gasto mensal médio: R$", round(dados["Gasto Mensal"].mean(), 2))
print("\nClientes por estado:")
print(clientes_estado.sort_values("Quantidade", ascending=False))
print("\nGasto total por gênero:")
print(gasto_genero)
