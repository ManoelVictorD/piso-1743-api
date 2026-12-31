"""CLI do piso: python src/cli.py 2027-01 servicos"""
import json
import sys

from piso_api import avaliar

if __name__ == "__main__":
    dados = {"competencia": sys.argv[1] if len(sys.argv) > 1 else "2027-01",
             "atividade_mei": sys.argv[2] if len(sys.argv) > 2 else "servicos"}
    print(json.dumps(avaliar(dados), ensure_ascii=False, indent=2))
