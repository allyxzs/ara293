import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from hospitalidade.core import ENTRADA_DEMO, analisar, demo, grafico_svg, mascarar_contato
from hospitalidade.server import criar_servidor


class TestNucleo(unittest.TestCase):
    def test_demo_cobertura_total(self):
        a = demo()
        self.assertEqual(a["novatos"], 9)
        self.assertEqual(a["acolhidos"], 9)
        self.assertEqual(a["cobertura"], 100)
        self.assertEqual(a["semAnfitriao"], [])

    def test_pareamento_por_afinidade_e_idioma(self):
        a = demo()
        pares = {p["novato"]: p for p in a["pareamentos"]}
        self.assertEqual(pares["Ana"]["anfitriao"], "Camila")      # retrato+filme
        self.assertEqual(pares["Bruno"]["anfitriao"], "Diego")     # rua + espanhol
        self.assertEqual(pares["Daniel"]["anfitriao"], "Otávio")   # noite+arquitetura, en
        self.assertTrue(all(p["idiomaOk"] for p in a["pareamentos"]))

    def test_capacidade_respeitada_e_sem_anfitriao(self):
        entrada = json.loads(json.dumps(ENTRADA_DEMO))
        entrada["anfitrioes"] = entrada["anfitrioes"][:1]  # só Camila, capacidade 3
        a = analisar(entrada)
        self.assertEqual(a["acolhidos"], 3)
        self.assertEqual(len(a["semAnfitriao"]), 6)
        self.assertTrue(any("sem anfitrião" in x for x in a["alertas"]))

    def test_jornada_quatro_etapas(self):
        self.assertEqual([j["etapa"] for j in demo()["jornada"]],
                         ["antes", "chegada", "durante", "depois"])

    def test_mascaramento(self):
        self.assertEqual(mascarar_contato("ana@exemplo.org"), "a***@exemplo.org")
        self.assertEqual(mascarar_contato("+55 11 90000-5678"), "***5678")
        bruto = json.dumps(demo())
        self.assertNotIn("convite-acolhida", bruto)
        self.assertNotIn("90000-5678", bruto)

    def test_entrada_invalida(self):
        with self.assertRaises(ValueError):
            analisar({"evento": {"nome": "x"}, "anfitrioes": [], "novatos": []})

    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Cobertura de acolhida", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.base = f"http://127.0.0.1:{cls.servidor.server_address[1]}"
        threading.Thread(target=cls.servidor.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def test_health_demo_pagina(self):
        with urllib.request.urlopen(self.base + "/api/health") as r:
            self.assertEqual(json.load(r), {"ok": True, "agente": "ara293", "porta": 2930})
        with urllib.request.urlopen(self.base + "/api/demo") as r:
            self.assertEqual(json.load(r)["cobertura"], 100)
        with urllib.request.urlopen(self.base + "/") as r:
            self.assertIn("Hospitalidade", r.read().decode())

    def test_post_analisar(self):
        req = urllib.request.Request(
            self.base + "/api/analisar",
            data=json.dumps(ENTRADA_DEMO).encode(),
            headers={"content-type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.load(r)["acolhidos"], 9)


if __name__ == "__main__":
    unittest.main()
