import pathlib
import tempfile
import unittest
from build import build_site


class TestUS4ProjectsAndLabs(unittest.TestCase):
    def test_labs_and_projects_routes_and_15_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)

            labs = (out / "laboratorios" / "index.html").read_text(encoding="utf-8")
            for name in ["Eletrônica Lab", "ESP Lab", "MicroPython Lab", "Arduino Lab", "IoT Lab", "ReHack Lab"]:
                self.assertIn(name, labs)
            self.assertIn("trilhas temáticas", labs.lower())

            catalog = (out / "projetos" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Da curiosidade ao primeiro circuito.", catalog)
            self.assertIn("pisca-led-esp32-c6", catalog)

            doc = (out / "projetos" / "pisca-led-esp32-c6" / "index.html").read_text(encoding="utf-8")
            for anchor in [
                'id="visao-geral"', 'id="objetivo"', 'id="conhecimentos"',
                'id="materiais"', 'id="aquisicao"', 'id="diagrama"',
                'id="pinagem"', 'id="ambiente"', 'id="firmware"',
                'id="codigo"', 'id="montagem"', 'id="testes"',
                'id="resultados"', 'id="problemas"', 'id="melhorias"',
            ]:
                self.assertIn(anchor, doc)


if __name__ == "__main__":
    unittest.main()
