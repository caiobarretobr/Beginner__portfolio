from pathlib import Path
from collections import deque

# 1 - CALC()

#   FAZ UMA OPERAÇÃO
#   MOSTRA NA TELA
#   ARMAZENA EM UM ARQUIVO "HISTORY.TXT"

# 2 - HISTORY()

#   MOSTRAR ÚLTIMAS 10 LINHAS DO ARQUIVO "HISTORY.TXT"

# 3 - CLEAN()
# 
#   LIMPAR O ARQUIVO "HISTORY.TXT"

FOLDER = Path(__file__).resolve().parent
DIRECTORY = FOLDER / "history.txt"

def display_calc():
    while True:
        n1 = input("Digite o 1o número: ")

        if n1.isdigit():
            n1 = float(n1)
            break
        else:
            print("Digite apenas números")

    while True:
        n2 = input("Digite o 2o Número: ")

        if n2.isdigit():
            n2 = float(n2)
            break
        else:
            print("Digite apenas números")

    while True:
        op = input("Digite a operação: ")

        if op == "+" or op == "-" or op == "*" or op == "/" or op == "**" or op == "%":
            break
        else:
            print("Digite um operador válido")

    resultado = calc(n1, n2, op)

    if resultado == False:
        print("Operação Inválida\n")

        return False
    else:
        resultado = (f"{n1} {op} {n2} = {resultado}")
        print(resultado + "\n")
        store(resultado)

def calc(n1, n2, op):

    match op:
        case "+":
            calc = n1 + n2
        case "-":
            calc = n1 - n2
        case "*":
            calc = n1 * n2
        case "/":
            try:
                calc = n1 / n2
            except ZeroDivisionError:
                calc = False
        case "**":
            calc = n1 ** n2
        case "%":
            calc = n1 % n2
    
    return calc

def store(calc):
    if calc == False:
        return
    else:
        with open(DIRECTORY, "a", encoding="utf-8") as file:
            file.write(f"{calc}\n")

        return

def display_history():
    lines = history()

    if lines == False:
        print("Não há histórico disponível.")
    else:
        for line in lines:
            print(line.strip())

def history():
    with open(DIRECTORY, "r", encoding="utf-8") as file:
        if DIRECTORY.stat().st_size == 0:
            return False
        else:
            lines = deque(file, maxlen=10)
            return lines

def display_clean():
    limpar = clean()

    if limpar == False:
        print("Não existe histórico para deletar\n")
    else:
        print("Histórico limpo!")

def clean():
    with open(DIRECTORY, "a", encoding="utf-8") as file:

        if DIRECTORY.stat().st_size == 0:
            return False
        else:
            with open(DIRECTORY, "w", encoding="utf-8") as file:
                return True 