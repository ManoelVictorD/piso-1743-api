import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from piso_api import avaliar


class TestPiso(unittest.TestCase):
    def test_dezembro_2026(self):
        self.assertEqual(avaliar({"competencia": "2026-12"})["mensal"], 1621.0)

    def test_janeiro_2027(self):
        r = avaliar({"competencia": "2027-01"})
        self.assertEqual((r["mensal"], r["diario"], r["hora"]), (1743.0, 58.10, 8.30))
        self.assertEqual(r["divisor_hora"], 210)

    def test_divisor_200(self):
        r = avaliar({"competencia": "2027-12",
                     "data_referencia": "2027-12-16"})
        self.assertEqual((r["divisor_hora"], r["hora"]), (200, 8.72))
        antes = avaliar({"competencia": "2027-12",
                         "data_referencia": "2027-12-15"})
        self.assertEqual(antes["divisor_hora"], 210)

    def test_das_mei(self):
        self.assertEqual(avaliar({"competencia": "2027-01"})["das_mei"], 92.15)
        r = avaliar({"competencia": "2027-01", "atividade_mei": "comercio"})
        self.assertEqual(r["das_mei"], 88.15)

    def test_fora_do_recorte_eh_nulo(self):
        self.assertIsNone(avaliar({"competencia": "2026-11"})["mensal"])

    def test_invalidos(self):
        self.assertFalse(avaliar({"competencia": "janeiro"})["ok"])
        self.assertFalse(avaliar({"competencia": "2027-13"})["ok"])
        self.assertFalse(avaliar({"competencia": "2027-01",
                                  "atividade_mei": "x"})["ok"])
