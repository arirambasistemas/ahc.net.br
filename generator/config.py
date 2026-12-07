"""Configurações centrais do site institucional Açaí Hacker Club."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

SITE_URL = "https://acaihackerclub.com.br"
DOMAIN = "acaihackerclub.com.br"
SITE_NAME = "Açaí Hacker Club"
SIGLA = "AHC"
SLOGAN = "Cultivando a curiosidade, construindo o futuro."
SIGNATURE = "Do Pará para o mundo."
ORIGIN = "Belém, Pará, Amazônia brasileira."
STATUS_TEXT = "COMUNIDADE EM FORMAÇÃO"
CONTACT_EMAIL = "contato@acaihackerclub.com.br"
UPDATED_ISO = "2026-12-06"
UPDATED_TXT = "6 de dezembro de 2026"

# Analytics opcional (ativar somente com token/ID reais e aviso adequado).
CF_BEACON_TOKEN = ""

NAV_ITEMS = [
    {"label": "Início", "slug": "home", "anchor": ""},
    {"label": "Manifesto", "slug": "manifesto", "anchor": ""},
    {"label": "Laboratórios", "slug": "laboratorios", "anchor": ""},
    {"label": "Projetos", "slug": "projetos", "anchor": ""},
    {"label": "Diário de laboratório", "slug": "diario", "anchor": ""},
    {"label": "Roadmap", "slug": "roadmap", "anchor": ""},
    {"label": "Participe", "slug": "home", "anchor": "#parcerias"},
]

FOOTER_COLUMNS = [
    {
        "title": "Comunidade",
        "links": [
            {"label": "Sobre", "slug": "sobre", "anchor": ""},
            {"label": "Manifesto", "slug": "manifesto", "anchor": ""},
            {"label": "Código de conduta", "slug": "codigo-de-conduta", "anchor": ""},
            {"label": "Roadmap", "slug": "roadmap", "anchor": ""},
        ],
    },
    {
        "title": "Laboratórios",
        "links": [
            {"label": "Eletrônica", "slug": "laboratorios", "anchor": "#eletronica-lab"},
            {"label": "ESP32", "slug": "laboratorios", "anchor": "#esp-lab"},
            {"label": "MicroPython", "slug": "laboratorios", "anchor": "#micropython-lab"},
            {"label": "Arduino", "slug": "laboratorios", "anchor": "#arduino-lab"},
            {"label": "IoT", "slug": "laboratorios", "anchor": "#iot-lab"},
            {"label": "ReHack", "slug": "laboratorios", "anchor": "#rehack-lab"},
        ],
    },
    {
        "title": "Conhecimento",
        "links": [
            {"label": "Projetos", "slug": "projetos", "anchor": ""},
            {"label": "Documentação", "slug": "projetos/pisca-led-esp32-c6", "anchor": ""},
            {"label": "Diário de laboratório", "slug": "diario", "anchor": ""},
        ],
    },
    {
        "title": "Participação",
        "links": [
            {"label": "Parcerias", "slug": "home", "anchor": "#parcerias"},
            {"label": "Contato", "slug": "contato", "anchor": ""},
            {"label": "Política de privacidade", "slug": "politica-de-privacidade", "anchor": ""},
        ],
    },
]
