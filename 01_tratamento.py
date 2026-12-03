# Tratamento dos dados com Pandas
import pandas as pd

# Carregar o arquivo original
dados = pd.read_csv("clientes_tratados.csv")

# Converter a coluna de cadastro para formato de data
dados["Data de Cadastro"] = pd.to_datetime(dados["Data de Cadastro"])

# Conferir os dados
print("Primeiras linhas:")
print(dados.head())

print("\nInformações:")
print(dados.info())

print("\nValores ausentes:")
print(dados.isnull().sum())

# Salvar os dados preparados
dados.to_csv("clientes_tratados.csv", index=False, encoding="utf-8-sig")
print("\nArquivo preparado com sucesso!")
