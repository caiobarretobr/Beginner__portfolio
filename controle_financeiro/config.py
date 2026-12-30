from pathlib import Path

CATEGORIAS_DESPESA = ["Alimentacao", "Transporte", "Moradia", "Saude", "Lazer", "Educacao", "Outros"]
CATEGORIAS_RECEITA = ["Salario", "Freelance", "Presentes", "Outros"]
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

BASE_DIR = Path(__file__).resolve().parent
FILE = BASE_DIR / "extrato.json"