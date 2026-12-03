import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard de Clientes", page_icon="📊", layout="wide")

@st.cache_data
def carregar_dados():
    dados = pd.read_csv("clientes_tratados.csv")
    dados["Data de Cadastro"] = pd.to_datetime(dados["Data de Cadastro"])
    return dados

dados = carregar_dados()

st.title("📊 Dashboard de Análise de Clientes")
st.write(
    "Este dashboard apresenta informações de 50 clientes, considerando idade, "
    "gasto mensal, gênero, estado e data de cadastro. Use os filtros para explorar os dados."
)

# Filtros
st.sidebar.header("Filtros")
generos = sorted(dados["Gênero"].dropna().unique().tolist())
estados = sorted(dados["Estado"].dropna().unique().tolist())

genero_selecionado = st.sidebar.multiselect(
    "Selecione o gênero", generos, default=generos
)
estado_selecionado = st.sidebar.multiselect(
    "Selecione o estado", estados, default=estados
)

filtrados = dados[
    dados["Gênero"].isin(genero_selecionado)
    & dados["Estado"].isin(estado_selecionado)
]

if filtrados.empty:
    st.warning("Nenhum cliente encontrado com os filtros selecionados.")
    st.stop()

# Indicadores
col1, col2, col3 = st.columns(3)
col1.metric("Clientes", len(filtrados))
col2.metric("Gasto mensal total", f"R$ {filtrados['Gasto Mensal'].sum():,.2f}")
col3.metric("Idade média", f"{filtrados['Idade'].mean():.1f} anos")

st.divider()
st.subheader("Gráficos")

# 1. Clientes por estado
clientes_estado = filtrados.groupby("Estado").size().reset_index(name="Quantidade")
fig1 = px.bar(clientes_estado, x="Estado", y="Quantidade",
              title="1. Quantidade de clientes por estado",
              labels={"Estado": "Estado", "Quantidade": "Clientes"})
st.plotly_chart(fig1, use_container_width=True)

# 2. Gasto total por estado
gasto_estado = filtrados.groupby("Estado")["Gasto Mensal"].sum().reset_index()
fig2 = px.bar(gasto_estado, x="Estado", y="Gasto Mensal",
              title="2. Gasto mensal total por estado",
              labels={"Estado": "Estado", "Gasto Mensal": "Gasto mensal (R$)"})
st.plotly_chart(fig2, use_container_width=True)

# 3. Distribuição das idades
fig3 = px.histogram(filtrados, x="Idade", nbins=10,
                    title="3. Distribuição da idade dos clientes",
                    labels={"Idade": "Idade", "count": "Quantidade"})
st.plotly_chart(fig3, use_container_width=True)

# 4. Gasto mensal por gênero
gasto_genero = filtrados.groupby("Gênero")["Gasto Mensal"].sum().reset_index()
fig4 = px.bar(gasto_genero, x="Gênero", y="Gasto Mensal",
              title="4. Gasto mensal total por gênero",
              labels={"Gênero": "Gênero", "Gasto Mensal": "Gasto mensal (R$)"})
st.plotly_chart(fig4, use_container_width=True)

# 5. Cadastros por mês
cadastros = filtrados.copy()
cadastros["Mês"] = cadastros["Data de Cadastro"].dt.to_period("M").astype(str)
cadastros_mes = cadastros.groupby("Mês").size().reset_index(name="Quantidade")
fig5 = px.line(cadastros_mes, x="Mês", y="Quantidade", markers=True,
               title="5. Quantidade de cadastros por mês",
               labels={"Mês": "Mês", "Quantidade": "Cadastros"})
st.plotly_chart(fig5, use_container_width=True)

# 6. Relação entre idade e gasto mensal
fig6 = px.scatter(filtrados, x="Idade", y="Gasto Mensal", color="Gênero",
                  hover_name="Nome",
                  title="6. Relação entre idade e gasto mensal",
                  labels={"Idade": "Idade", "Gasto Mensal": "Gasto mensal (R$)",
                          "Gênero": "Gênero"})
st.plotly_chart(fig6, use_container_width=True)


