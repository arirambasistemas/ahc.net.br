# ADR 0001 — Gerador Estático Próprio em Python 3 (Zero Dependências Externas)

- **Status**: Aceito
- **Data**: 2026-12-06
- **Contexto**: O Açaí Hacker Club precisa publicar sua plataforma institucional, educacional e comunitária (`https://acaihackerclub.com.br/`) com máxima simplicidade operacional, baixo custo, alta performance (Web Vitals/Lighthouse), segurança e independência tecnológica.
- **Decisão**: Adotar um gerador estático próprio em Python 3 utilizando exclusivamente a biblioteca padrão, gerando HTML5 semântico, CSS3 moderno com tokens do Design System, JavaScript vanilla mínimo e SVG vetorial/pixel-art, com deploy automatizado no GitHub Pages via GitHub Actions.
- **Consequências**:
  - Elimina cadeia de dependências externas (`node_modules` / `pip`), reduzindo riscos de vulnerabilidades e custo de manutenção.
  - Exige que conteúdo editorial e técnico seja mantido em `data/*.json` e `content/**/*.html` validados pelo próprio gerador e suíte `unittest`.
  - Caso requisitos futuros exijam CMS, autenticação ou backend dinâmico, uma nova ADR deverá documentar a evolução.
