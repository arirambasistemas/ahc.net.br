import pathlib
import tempfile
import unittest
from build import build_site


class TestUS1HomeAndManifesto(unittest.TestCase):
    def test_home_has_required_institutional_identity_and_truthfulness(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)
            home = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("BELÉM · PARÁ · AMAZÔNIA", home)
            self.assertIn("COMUNIDADE EM FORMAÇÃO", home)
            self.assertIn("Cultivando a", home)
            self.assertIn("curiosidade", home)
            self.assertIn("Ferramentas para construir o futuro", home)
            self.assertIn("Desmontamos para entender.", home)
            self.assertIn("Um laboratório construído por todos.", home)
            self.assertIn("representação conceitual", home.lower())
            self.assertIn("Liberdade para experimentar", home)
            self.assertIn("O próximo experimento começa com você.", home)

    def test_manifesto_route_exists_with_full_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)
            manifesto = out / "manifesto" / "index.html"
            self.assertTrue(manifesto.exists())
            text = manifesto.read_text(encoding="utf-8")
            self.assertIn("Do Pará para o mundo.", text)
            self.assertIn("Não se trata apenas de pagar por acesso.", text)


if __name__ == "__main__":
    unittest.main()
