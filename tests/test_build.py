import pathlib
import tempfile
import unittest
from build import build_site


class TestBuild(unittest.TestCase):
    def test_build_generates_core_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)
            self.assertTrue((out / "index.html").exists())
            self.assertTrue((out / "404.html").exists())
            self.assertTrue((out / "sitemap.xml").exists())
            self.assertTrue((out / "robots.txt").exists())
            self.assertTrue((out / "CNAME").exists())
            self.assertTrue((out / ".nojekyll").exists())
            self.assertTrue((out / "assets" / "style.css").exists())
            self.assertTrue((out / "assets" / "app.js").exists())

    def test_preview_uses_relative_index_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=True)
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("manifesto/index.html", html)


if __name__ == "__main__":
    unittest.main()
