"""Piso salarial por competência, com decreto, divisor e DAS do MEI."""
from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal


def _q(valor: Decimal) -> float:
    return float(valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def avaliar(dados: dict) -> dict:
    """Devolve valores do piso para a competência pedida (AAAA-MM)."""
    comp = str(dados.get("competencia", ""))
    partes = comp.split("-")
    if len(partes) != 2 or not all(p.isdigit() for p in partes):
        return {"ok": False, "erro": "Competência no formato AAAA-MM."}
    ano, mes = int(partes[0]), int(partes[1])
    if not 1 <= mes <= 12:
        return {"ok": False, "erro": "Mês fora de 1 a 12."}
    if (ano, mes) < (2026, 12):
        return {"ok": True, "competencia": comp, "mensal": None,
                "motivo": "Fora do recorte publicado nesta API; valor não inventado."}
    if (ano, mes) == (2026, 12):
        mensal, decreto = Decimal(1621), "valor vigente em dezembro/2026"
    else:
        mensal, decreto = Decimal(1743), "Decreto nº 13.219, de 23/12/2026"
    divisor = 210
    if str(dados.get("data_referencia", "")) >= "2027-12-16":
        divisor = 200
    atividade = str(dados.get("atividade_mei", "servicos"))
    extra = {"comercio": Decimal(1), "servicos": Decimal(5),
             "ambos": Decimal(6)}.get(atividade)
    if extra is None:
        return {"ok": False, "erro": "Atividade do MEI fora do recorte."}
    return {
        "ok": True, "competencia": comp, "mensal": _q(mensal),
        "diario": _q(mensal / 30), "hora": _q(mensal / divisor),
        "divisor_hora": divisor, "fundamento": decreto,
        "das_mei": _q(mensal * Decimal("0.05") + extra),
        "aviso": "Competência manda, não a data do pagamento.",
    }
