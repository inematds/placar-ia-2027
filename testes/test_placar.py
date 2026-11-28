#!/usr/bin/env python3
"""Testes offline do placar.py: python3 testes/test_placar.py"""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import placar  # noqa: E402

CAMPOS = ["id", "titulo", "previsao", "sinal", "onde_conferir", "conferir_ate", "estado", "estado_em", "fazer_agora"]


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        placar.main(list(args))
    return buf.getvalue()


class TestPlacar(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.meu = str(pathlib.Path(self.tmp.name) / "meu.json")
        self.dados = json.loads((RAIZ / "placar.json").read_text(encoding="utf-8"))

    def tearDown(self):
        self.tmp.cleanup()

    def test_dez_previsoes_completas(self):
        ps = self.dados["previsoes"]
        self.assertEqual(len(ps), 10)
        for p in ps:
            for c in CAMPOS:
                self.assertTrue(str(p.get(c, "")).strip(), f"previsão {p.get('id')} sem {c}")
            self.assertRegex(p["conferir_ate"], r"^\d{4}-\d{2}-\d{2}$")

    def test_perfis_apontam_previsoes_que_existem(self):
        ids = {p["id"] for p in self.dados["previsoes"]}
        self.assertGreaterEqual(len(self.dados["perfis"]), 3)
        for k, pf in self.dados["perfis"].items():
            self.assertEqual(len(pf["previsoes"]), 3, k)
            self.assertTrue(set(pf["previsoes"]) <= ids, k)
            self.assertTrue(pf["plano_30_dias"].strip(), k)

    def test_ver_sem_status_comeca_em_zero(self):
        out = rodar("--meu", self.meu, "ver")
        self.assertIn("0 de 10 pontos", out)
        self.assertEqual(out.count("⏳"), 10)

    def test_marcar_e_contar(self):
        rodar("--meu", self.meu, "marcar", "7", "aconteceu", "--nota", "vi", "--data", "2027-12-31")
        rodar("--meu", self.meu, "marcar", "3", "parcial", "--data", "2027-12-31")
        out = rodar("--meu", self.meu, "ver")
        self.assertIn("1.5 de 10 pontos", out)
        rel = rodar("--meu", self.meu, "relatorio", "--data", "2027-12-31")
        self.assertIn("**1.5 de 10**", rel)
        self.assertIn("| 7 |", rel)

    def test_para_perfil(self):
        k = next(iter(self.dados["perfis"]))
        out = rodar("--meu", self.meu, "para", k)
        self.assertIn("Plano de 30 dias", out)

    def test_previsao_inexistente_falha(self):
        with self.assertRaises(SystemExit):
            rodar("--meu", self.meu, "ver", "99")

    def test_nada_de_morte_nem_credito(self):
        txt = (RAIZ / "placar.json").read_text(encoding="utf-8").lower()
        for proibido in ("ai grid", "newsletter", "o autor do vídeo", "o vídeo cita"):
            self.assertNotIn(proibido, txt)


if __name__ == "__main__":
    unittest.main(verbosity=2)
