# Guia de Validação Rápida (Quickstart): Açaí Hacker Club — Website v1.0

**Feature**: `001-ahc-website-v1`

## Pré-requisitos

- Python 3.10+ instalado (`python3 --version`).
- Nenhuma dependência externa (`pip` / `npm` não são necessários).

## Cenários de Validação Executáveis

### 1. Executar Suíte de Testes Unitários e de Contrato

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

**Resultado esperado**: Todos os testes de validação de esquemas (`projects.json`, `labs.json`, `articles.json`), geração de rotas, regras de veracidade e contratos passam com exit code `0`.

### 2. Gerar Build de Produção e Preview Local

```bash
python3 build.py
python3 build.py --preview
```

**Resultado esperado**:
- `dist/` gerado com links limpos (`/manifesto/`, `/projetos/`, etc.), `sitemap.xml`, `robots.txt`, `404.html`, `CNAME` e `.nojekyll`.
- `preview/` gerado para abertura direta no navegador sem servidor.

### 3. Executar Verificador de Integridade, Links e SEO

```bash
python3 tools/check.py dist
```

**Resultado esperado**: Exit code `0`, confirmando ausência de links internos quebrados, âncoras inválidas, páginas sem `title`/`meta description`/`canonical`, imagens sem `alt` ou termos proibidos pela Constituição.

### 4. Validação Manual / Visual no Navegador

1. Abrir `preview/index.html` (ou servir `dist/` via `python3 -m http.server -d dist 8080`).
2. Verificar responsividade em viewport mobile (`375px`) e desktop (`1280px+`).
3. Testar o **AHC Hardware Lab**: alternar LED, ajustar temperatura, trocar GPIO, pausar/retomar e copiar código MicroPython.
4. Testar os filtros do **Catálogo de Projetos** (`/projetos/`) e a navegação por âncoras em uma página de documentação técnica (`/projetos/<slug>/`).
5. Testar validação e comportamento honesto (sem sucesso simulado) no formulário de **Membros Fundadores**.
