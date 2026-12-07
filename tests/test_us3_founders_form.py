import pathlib
import tempfile
import unittest
from build import build_site


class TestUS3PartnershipsAndNoFounders(unittest.TestCase):
    def test_no_founding_members_mentions_in_generated_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)
            for html_file in out.rglob("*.html"):
                content = html_file.read_text(encoding="utf-8").lower()
                self.assertNotIn("membro fundador", content, f"Menção encontrada em {html_file}")
                self.assertNotIn("membros fundadores", content, f"Menção encontrada em {html_file}")
                self.assertNotIn("membros-fundadores", content, f"Menção encontrada em {html_file}")
                self.assertNotIn("equipe fundadora", content, f"Menção encontrada em {html_file}")

            home = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("Quero apoiar o Açaí Hacker Club.", home)


if __name__ == "__main__":
    unittest.main()
