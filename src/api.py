"""API HTTP local do piso por competência (somente biblioteca padrão)."""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from piso_api import avaliar


class Manipulador(BaseHTTPRequestHandler):
    """GET /piso?competencia=2027-01 devolve o valor com fundamento."""

    def do_GET(self) -> None:
        rota = urlparse(self.path)
        if rota.path != "/piso":
            self._json(404, {"ok": False, "erro": "Rota não encontrada."})
            return
        dados = {k: v[0] for k, v in parse_qs(rota.query).items()}
        resultado = avaliar(dados)
        self._json(200 if resultado.get("ok") else 422, resultado)

    def _json(self, status: int, corpo: dict) -> None:
        bruto = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(bruto)

    def log_message(self, *args: object) -> None:
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8765), Manipulador).serve_forever()
