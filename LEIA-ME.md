# Projeto: Dashboard de Análise de Clientes

## Integrantes
- Nome do integrante 1: ______________________________
- Nome do integrante 2: ______________________________

## Tema e objetivo
Tema: análise de dados de clientes.

Objetivo: analisar informações de clientes, como idade, gasto mensal, gênero, estado e data de cadastro, usando Pandas e Plotly. O dashboard permite filtrar os dados e comparar os resultados.

## Conjunto de dados
Arquivo utilizado: `clientes_tratados.csv`.

O arquivo possui 50 registros e 7 colunas: ID, Nome, Idade, Gasto Mensal, Gênero, Estado e Data de Cadastro. Não foram encontrados valores ausentes na conferência realizada.

**Fonte dos dados:** preencher com a fonte original indicada pelo professor ou pela dupla. Não foi possível identificar a origem original apenas pelo arquivo CSV.

## Arquivos do projeto
- `clientes_tratados.csv`: conjunto de dados utilizado.
- `01_tratamento.py`: leitura, conferência e preparação dos dados com Pandas.
- `02_analise_plotly.py`: quatro gráficos da etapa 3.
- `app.py`: dashboard Streamlit com seis gráficos e filtros.
- `requirements.txt`: bibliotecas necessárias.

## Como executar no computador
1. Instale Python.
2. Abra o terminal na pasta do projeto.
3. Instale as bibliotecas:

   `pip install -r requirements.txt`

4. Execute o dashboard:

   `streamlit run app.py`

5. O Streamlit abrirá o dashboard no navegador.

## Interpretação da etapa 3
1. **Clientes por estado:** permite identificar como os clientes estão distribuídos entre os estados.
2. **Gasto por gênero:** compara a soma dos gastos mensais entre os grupos de gênero.
3. **Distribuição das idades:** mostra quais faixas de idade aparecem com maior frequência.
4. **Idade e gasto:** permite observar visualmente se há algum padrão entre a idade e o gasto mensal.

As conclusões específicas devem ser conferidas nos gráficos gerados, pois os filtros e os dados exibidos podem alterar os resultados.

## Interatividade do dashboard
O dashboard possui dois filtros: gênero e estado. Ao alterar as seleções, os indicadores e os seis gráficos são atualizados.

## Publicação no Streamlit
1. Envie os arquivos do projeto para um repositório GitHub.
2. Acesse https://share.streamlit.io/ e entre com sua conta.
3. Escolha o repositório, a branch e o arquivo `app.py`.
4. Clique em Deploy.
5. Após a publicação, copie o link do dashboard para entregar ao professor.

## Observação
Antes da entrega, complete os nomes dos integrantes e informe a fonte original do conjunto de dados. Teste o dashboard e confira os resultados antes de publicar.
