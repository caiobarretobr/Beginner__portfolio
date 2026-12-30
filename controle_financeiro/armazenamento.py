import questionary
from datetime import datetime
import json
from pathlib import Path
from config import *

def validar_data(data_texto):
    try:
        datetime.strptime(data_texto, "%d/%m")
        return True
    except ValueError:
        return False


def ler_json():
    try:
        with FILE.open("r", encoding="utf-8") as f:
            list = json.load(f)

    except (json.JSONDecodeError, UnicodeDecodeError, FileNotFoundError):
        return False

    return True

def armazena_dados(json_disponivel, dados):
    if json_disponivel == True:
        with FILE.open("r", encoding="utf-8") as f:
            list = json.load(f)

        list.append(dados)

        with FILE.open("w", encoding="utf-8") as f:
            json.dump(list, f, indent=4, ensure_ascii=False)
    else:
        with FILE.open("w", encoding="utf-8") as f:
            json.dump([dados], f, indent=4)

    return