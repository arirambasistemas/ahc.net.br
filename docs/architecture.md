# Arquitetura do Site — Açaí Hacker Club

O site institucional do **Açaí Hacker Club** (`https://acaihackerclub.com.br/`) é gerado de forma estática por Python 3 sem dependências externas.

## Camadas

- `generator/`: configuração (`config.py`), validação de esquemas (`loaders.py`), templates/SEO (`templates.py`) e construtores de páginas (`builders.py`).
- `data/`: metadados estruturados (`labs.json`, `projects.json`, `articles.json`, `faq.json`).
- `content/`: fragmentos HTML5 semânticos desacoplados da apresentação.
- `parts/`: Design System (`style.css`), interações base (`app.js`) e simulador (`hardware-lab.js`).
- `brand/`: emblemas, favicons, ilustrações pixel art SVG e sprite de ícones.
- `tests/` e `tools/`: suíte `unittest` e verificador pós-build (`check.py`).
