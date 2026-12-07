import pathlib
import tempfile
import unittest
from build import build_site


class TestUS5DiaryAndInstitutional(unittest.TestCase):
    def test_diary_roadmap_and_institutional_routes(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)
            for route in [
                "diario/index.html",
                "diario/nascimento-acai-hacker-club/index.html",
                "roadmap/index.html",
                "sobre/index.html",
                "codigo-de-conduta/index.html",
                "politica-de-privacidade/index.html",
                "contato/index.html",
            ]:
                self.assertTrue((out / route).exists(), f"Rota ausente: {route}")

            home = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("A Amazônia também constrói tecnologia.", home)
            self.assertIn("Community Boot", home)
            self.assertIn("AHC Headquarters", home)
            self.assertIn("Comunidade", home)
            self.assertIn("Associados", home)
            self.assertIn("Mantenedores", home)

            sitemap = (out / "sitemap.xml").read_text(encoding="utf-8")
            self.assertIn("https://acaihackerclub.com.br/diario/", sitemap)
            self.assertIn("https://acaihackerclub.com.br/roadmap/", sitemap)


if __name__ == "__main__":
    unittest.main()
