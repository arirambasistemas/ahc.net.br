import unittest
from generator.loaders import (
    validate_project_record,
    validate_lab_record,
    validate_article_record,
    SchemaError,
)


class TestSchemas(unittest.TestCase):
    def test_valid_project_record(self):
        record = {
            "slug": "pisca-led-esp32-c6",
            "title": "Pisca LED com ESP32-C6",
            "summary": "Primeiro circuito com MicroPython.",
            "level": "Iniciante",
            "technologies": ["MicroPython", "ESP32"],
            "components": ["ESP32-C6", "LED", "Resistor 220R"],
            "concepts": ["GPIO", "Saída digital"],
            "estimated_time": "30 min",
            "status": "Proposta",
            "cover": "assets/illustrations/esp32-c6-lab.svg",
            "cover_alt": "Ilustração do ESP32-C6",
            "repository_url": None,
            "board_compatibility": "ESP32-C6 DevKit",
            "electrical_warnings": ["Usar resistor limitador de corrente."],
            "content_file": "content/projects/pisca-led-esp32-c6.html",
        }
        self.assertEqual(validate_project_record(record)["slug"], "pisca-led-esp32-c6")

    def test_invalid_project_status_raises(self):
        bad = {"slug": "x", "status": "Invalido"}
        with self.assertRaises(SchemaError):
            validate_project_record(bad)

    def test_valid_lab_record(self):
        lab = {
            "id": "01",
            "slug": "eletronica-lab",
            "title": "Eletrônica Lab",
            "description": "Trilha temática de fundamentos.",
            "technologies": ["Multímetro", "Protoboard"],
            "illustration": "assets/illustrations/bancada.svg",
            "illustration_alt": "Bancada eletrônica",
            "target_filter": "Eletrônica",
        }
        self.assertEqual(validate_lab_record(lab)["id"], "01")

    def test_valid_article_record(self):
        article = {
            "slug": "nascimento-acai-hacker-club",
            "title": "O nascimento do Açaí Hacker Club",
            "category": "Cultura hacker",
            "summary": "Por que estamos construindo o AHC.",
            "author": "Comunidade AHC",
            "updated_at": "2026-12-06",
            "cover": "assets/illustrations/belem-sunset.svg",
            "cover_alt": "Belém ao pôr do sol",
            "references": ["https://acaihackerclub.com.br/manifesto/"],
            "content_file": "content/articles/nascimento-acai-hacker-club.html",
        }
        self.assertEqual(validate_article_record(article)["slug"], "nascimento-acai-hacker-club")


if __name__ == "__main__":
    unittest.main()
