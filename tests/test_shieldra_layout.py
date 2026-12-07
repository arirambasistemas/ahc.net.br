import pathlib
import tempfile
import unittest
from build import build_site


class TestShieldraLayoutFidelity(unittest.TestCase):
    def test_shieldra_inspired_structure_and_ahc_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)
            home = (out / "index.html").read_text(encoding="utf-8")

            # Hero & console
            self.assertIn("eyebrow-pill", home)
            self.assertIn("hero-tech-grid", home)
            self.assertIn("lab-console-bar", home)

            # Manifesto 2-col + floating truth badge
            self.assertIn("manifesto-frame", home)
            self.assertIn("floating-badge", home)
            self.assertIn("Comunidade em Formação", home)

            # Principles & numbered service cards
            self.assertIn("principles-grid", home)
            self.assertIn("service-card", home)
            self.assertIn("service-arrow", home)

            # Featured center tier without prices
            self.assertIn("card-featured", home)
            self.assertNotIn("R$", home)

            # No neon green primary accent
            css = (out / "assets" / "style.css").read_text(encoding="utf-8")
            self.assertNotIn("#39ff14", css.lower())
            self.assertNotIn("#00ff00", css.lower())


if __name__ == "__main__":
    unittest.main()
