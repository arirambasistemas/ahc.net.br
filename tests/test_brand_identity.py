import json
import pathlib
import tempfile
import unittest
from build import build_site


class TestOfficialBrandIdentity(unittest.TestCase):
    def test_official_brand_assets_and_favicons_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)

            for rel in [
                "favicon.ico",
                "favicon.svg",
                "favicon-16.png",
                "favicon-32.png",
                "favicon-48.png",
                "favicon-64.png",
                "favicon-128.png",
                "apple-touch-icon-180.png",
                "icon-192.png",
                "icon-512.png",
                "site.webmanifest",
                "assets/emblems/ahc-emblem.svg",
                "assets/emblems/ahc-emblem.png",
                "assets/emblems/ahc-logo-horizontal.svg",
                "assets/emblems/ahc-social.svg",
                "assets/emblems/ahc-social-1024.png",
            ]:
                self.assertTrue((out / rel).exists(), f"Ativo oficial ausente: {rel}")

            self.assertFalse((out / "assets" / "emblems" / "ahc-icon.svg").exists())
            self.assertFalse((out / "assets" / "emblems" / "ahc-mono.svg").exists())

            manifest = json.loads((out / "site.webmanifest").read_text(encoding="utf-8"))
            srcs = [i["src"] for i in manifest["icons"]]
            self.assertIn("/icon-192.png", srcs)
            self.assertIn("/icon-512.png", srcs)

            home = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("assets/emblems/ahc-emblem.svg", home)
            self.assertIn("assets/emblems/ahc-logo-horizontal.svg", home)
            self.assertIn("assets/emblems/ahc-social.svg", home)
            self.assertIn("apple-touch-icon-180.png", home)
            self.assertIn("ahc-social-1024.png", home)


if __name__ == "__main__":
    unittest.main()
