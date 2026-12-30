import csv
import os

dict1 = {"nome": "Caio", "pontos": 100}
dict2 = {"nome": "Ana", "pontos": 150}

arquivo_csv = "placar.csv"
colunas = ["nome", "pontos"]

# Verifica se o arquivo não existe ou está vazio para saber se precisa de cabeçalho
escrever_cabecalho = not os.path.exists(arquivo_csv) or os.path.getsize(arquivo_csv) == 0

with open(arquivo_csv, mode="a", newline="", encoding="utf-8") as arquivo:
    escritor = csv.DictWriter(arquivo, fieldnames=colunas)

    if escrever_cabecalho:
        escritor.writeheader()

    # Adiciona os dois dicionários de uma vez
    escritor.writerows([dict1, dict2])
