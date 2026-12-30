import csv
import json
import os
from config import *

# Transfere/Atualiza os dados do resumo mensal para um arquivo .csv
def exporta_resumo(resumo, mes):
    file = BASE_DIR / f"resumo-{mes.lower()}.csv"

    with open(file, mode="w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)

        for chave, valor in resumo.items():
            escritor.writerow([chave,valor])

    return True

# Filtra o extrato em uma lista dicionários com dicionários apenas do mês correspondente usando list comprehension
# Cria um dicionário contendo uma chave para cada valor: total de despesas, total de receitas, 1 chave para cada categoria de despesa, saldo total
def gera_resumo(mes):
    match mes:
        case "Janeiro":
            mes = "01"
        case "Fevereiro":
            mes = "02"
        case "Março":
            mes = "03"
        case "Abril":
            mes = "04"
        case "Maio":
            mes = "05"
        case "Junho":
            mes = "06"
        case "Julho":
            mes = "07"
        case "Agosto":
            mes = "08"
        case "Setembro":
            mes = "09"
        case "Outubro":
            mes = "10"
        case "Novembro":
            mes = "11"
        case "Dezembro":
            mes = "12"

    with FILE.open("r", encoding="utf-8") as f:
        list = json.load(f)

        list = [item for item in list if item["Data"].endswith(f"/{mes}")]

    if len(list) == 0:
        return False
    else:
        total_valores = {"Receita": 0, "Despesa": 0}

        for d in list:
            for key, value in d.items(): 
                if key == "Valor":
                    if d["Tipo"] == "Despesa":
                        try:
                            total_valores["Despesa"] += value
                        except KeyError:
                            total_valores["Despesa"] = value
                        
                        match d["Categoria"]:
                            case "Transporte":
                                try:
                                    total_valores[d["Categoria"]] += value
                                except KeyError:
                                    total_valores[d["Categoria"]] = value
                            case "Alimentacao":
                                try:
                                    total_valores[d["Categoria"]] += value
                                except KeyError:
                                    total_valores[d["Categoria"]] = value
                            case "Moradia":
                                try:
                                    total_valores[d["Categoria"]] += value
                                except KeyError:
                                    total_valores[d["Categoria"]] = value
                            case "Saude":
                                try:
                                    total_valores[d["Categoria"]] += value
                                except KeyError:
                                    total_valores[d["Categoria"]] = value
                            case "Lazer":
                                try:
                                    total_valores[d["Categoria"]] += value
                                except KeyError:
                                    total_valores[d["Categoria"]] = value
                            case "Educacao":
                                try:
                                    total_valores[d["Categoria"]] += value
                                except KeyError:
                                    total_valores[d["Categoria"]] = value
                            case "Outros":
                                try:
                                    total_valores[d["Categoria"]] += value
                                except KeyError:
                                    total_valores[d["Categoria"]] = value

                    if d["Tipo"] == "Receita":
                        try:
                            total_valores["Receita"] += value
                        except KeyError:
                            total_valores["Receita"] = value

        if "Despesa" not in total_valores:
            total_valores["Despesa"] = 0
        if "Receita" not in total_valores:
            total_valores["Receita"] = 0    
                            
        total_valores["Saldo Total"] = total_valores["Receita"] - total_valores["Despesa"]
        return total_valores