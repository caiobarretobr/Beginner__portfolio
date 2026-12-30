from armazenamento import *
from relatorio import *
import questionary
from config import *

# -- ESTRUTURA PRINCIPAL --
# Controle financeiro
# Opções:
#     Adicionar receita
#     Adicionar despesa
#     Exportar resumo do extrato mensal
# 
# Adicionar receita/despesa
# Informações obrigatórias (Adicionar receita/Despesa):
#     - data válida
#     - valor em reais
#     - categoria
#     - descrição
# Carreaga no arquivo .json

# Conversa com o usuário
# Chama funções
def main():

    while True:
        print("---Controle Financeiro----")

        option = questionary.select(
            "Escolha uma opção",
            choices = [
                "Adicionar receita",
                "Adicionar despesa",
                "Exportar resumo do extrato mensal",
                "Sair"
            ]
        ).ask()
        
        match option:
            case "Adicionar receita":
                dados = captura_dados("Receita")
                armazena_dados(ler_json(), dados)
                print("Dados armazenados com sucesso!")
                
            case "Adicionar despesa":
                dados = captura_dados("Despesa")
                armazena_dados(ler_json(), dados)
                print("Dados armazenados com sucesso!")

            case "Exportar resumo do extrato mensal":
                mes = pergunta_mes()
                resumo_mensal = gera_resumo(mes)

                if resumo_mensal == False:
                    print(f"Não existem dados para {mes}.\n")
                else:
                    exporta_resumo(resumo_mensal, mes)
                    print(f"Resumo de {mes} criado: resumo-{mes.lower()}.csv\n")
            case _:
                break

def captura_dados(tipo):
    dados = {
        "Tipo": tipo,
        "Nome": pergunta_nome(),
        "Data": pergunta_data(),
        "Valor": pergunta_valor(tipo),
        "Categoria": pergunta_categoria(tipo),
        "Descricao": pergunta_descricao()
    }

    return dados

def pergunta_nome():
    while True:
        try:
            answer = str(input("Adicione um nome: "))
            return answer
        except ValueError:
            print("O nome deve conter letras")

def pergunta_data():
    while True:
        answer = str(input("Data (Ex: dd/mm): "))

        if not validar_data(answer):
            print("Digite uma data válida")
        else:
            return answer

def pergunta_valor(tipo):
    while True:
        try:
            answer = input(f"Valor da {tipo}: R$")
            valor = float(answer.replace(",", "."))
            return valor
        except ValueError:
            print("Digite apenas números")

def pergunta_categoria(tipo):
    if tipo == "Despesa":
        categoria = questionary.select(
            "Selecione a categoria",
            choices = CATEGORIAS_DESPESA
        ).ask()

    else:
        categoria = questionary.select(
            "Selecione a categoria",
            choices = CATEGORIAS_RECEITA
        ).ask()     

    return categoria

def pergunta_descricao():
    while True:
        answer = str(input("Adicione uma descrição: "))

        if len(answer) < 50:
            return answer
        else:
            print("A descrição deve ter até 50 caracteres")

def pergunta_mes():
    mes = questionary.select(
        "Escolha seu mês:",
        choices = MESES
    ).ask()

    return mes

if __name__ == "__main__":
    main()