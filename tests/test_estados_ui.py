import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from piso_api import avaliar  # noqa: E402


class TestEstadosUi(unittest.TestCase):
    """Estados da interface: loading skeleton, empty e error."""

    def _ler(self, nome):
        raiz = pathlib.Path(__file__).resolve().parent.parent
        return (raiz / nome).read_text(encoding="utf-8")

    def test_loading_skeleton_com_aria_busy(self):
        html = self._ler("index.html")
        self.assertIn("skeleton", html)
        self.assertIn('aria-busy="true"', html)
        self.assertIn("Carregando", html)

    def test_empty_vazio_inicial_declarado(self):
        # empty: fora do recorte devolve nulo declarado, nunca zero
        r = avaliar({"competencia": "2026-11"})
        self.assertIsNone(r["mensal"])
        self.assertIn("não inventado", r["motivo"])

    def test_error_erro_com_recuperacao(self):
        js = self._ler("assets/app.js")
        self.assertIn('role", "alert"', js)
        self.assertIn("calcule de novo", js)
        self.assertIn("forced-colors", self._ler("assets/style.css"))
