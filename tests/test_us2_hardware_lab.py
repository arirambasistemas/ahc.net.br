import pathlib
import tempfile
import unittest
from build import build_site


class TestUS2HardwareLab(unittest.TestCase):
    def test_hardware_lab_panel_and_disclaimers(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            build_site(out_dir=out, preview=False)
            home = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("AHC Hardware Lab", home)
            self.assertIn("Do código ao mundo físico.", home)
            self.assertIn("ESP32-C6", home)
            self.assertIn("MicroPython", home)
            self.assertIn("from machine import Pin", home)
            self.assertIn("simulação", home.lower())
            self.assertIn("GPIO", home)
            self.assertTrue((out / "assets" / "hardware-lab.js").exists())


if __name__ == "__main__":
    unittest.main()
