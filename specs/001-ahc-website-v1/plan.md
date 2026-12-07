# Plano de Implementação: Açaí Hacker Club — Website v1.0

**Branch**: `001-ahc-website-v1` | **Data**: 2026-12-06 | **Spec**: [spec.md](file:///Users/thalysonwilker/Projects/Ariramba/ahc.net.br/specs/001-ahc-website-v1/spec.md)

**Input**: Especificação funcional em `specs/001-ahc-website-v1/spec.md` e Constituição Oficial em `.specify/memory/constitution.md`.

## Summary

Construir a primeira versão do site institucional, educacional e comunitário do **Açaí Hacker Club (AHC)** (`https://acaihackerclub.com.br/`) com identidade **Amazonian Retrofuturism** em pixel art, utilizando um gerador estático próprio em **Python 3 (apenas biblioteca padrão, zero dependências externas)**, **HTML5 semântico**, **CSS moderno** com Design System centralizado, **JavaScript vanilla** mínimo (para o simulador **AHC Hardware Lab**, filtros do catálogo/diário e formulário de membros fundadores) e **SVG** vetorial pixel-aligned.

## Technical Context

**Language/Version**: Python 3.10+ (gerador estático e verificadores), HTML5, CSS3 moderno, JavaScript (ES6+ vanilla)

**Primary Dependencies**: Nenhuma dependência externa de runtime ou build (apenas biblioteca padrão do Python 3 e APIs nativas do navegador)

**Storage**: Arquivos estáticos versionados no repositório (`data/*.json` para metadados estruturados e `content/**/*.html` para conteúdo editorial/técnico)

**Testing**: `unittest` (biblioteca padrão Python) para testes unitários e de contrato + `tools/check.py` para integridade de links, âncoras, SEO, acessibilidade básica e veracidade institucional

**Target Platform**: Web estática (navegadores modernos desktop e mobile), hospedagem via GitHub Pages + GitHub Actions

**Project Type**: Aplicação web estática institucional e educacional (SSG próprio)

**Performance Goals**: LCP < 2,5 s, CLS < 0,1, INP ≤ 200 ms, Lighthouse ≥ 90 (Performance) e ≥ 95 (Accessibility, Best Practices, SEO)

**Constraints**: Zero dependências externas; sem backend/banco de dados na v1; sem execução de código Python arbitrário no simulador; sem simulação de sucesso no formulário quando endpoint não estiver configurado; conformidade estrita com WCAG 2.2 AA e LGPD

**Scale/Scope**: 1 landing page completa + 11 rotas institucionais/listagem + suporte estruturado para até 30 projetos (10 iniciantes, 10 intermediários, 10 avançados) e artigos do Diário de Laboratório

## Constitution Check

*GATE: Verificação pré-design e pós-design em relação à Constituição Oficial (`v1.0.0`).*

| Princípio / Gate | Status | Verificação |
|---|---|---|
| I. Propósito Comunitário e Veracidade | APROVADO | Status `COMUNIDADE EM FORMAÇÃO`; nenhuma sede, associação, parceiro ou métrica fictícia. |
| II. Conhecimento Aberto | APROVADO | Autoria, referências e licenças explícitas nos projetos e artigos; sem segredos versionados. |
| III. Identidade Amazônica | APROVADO | Conceito *Amazonian Retrofuturism*, emblema AHC, paisagens de Belém e paleta oficial sem clichês. |
| IV. Arquitetura Modular | APROVADO | Separação clara entre `data/`, `content/`, `generator/`, `parts/`, `brand/`, `tests/` e `tools/`. |
| V. Simplicidade Operacional | APROVADO | Gerador estático em Python 3 stdlib sem dependências externas ou banco de dados. |
| VI. Design System | APROVADO | Tokens CSS centralizados com paleta institucional, tipografias definidas e referência estrutural Shieldra. |
| VII. Qualidade Educacional | APROVADO | 15 seções de documentação técnica, estados explícitos de projeto e distinção esperado vs. observado. |
| VIII. Segurança Eletrônica | APROVADO | Avisos elétricos e compatibilidade explícita de placa (ex.: ESP32-C6) em projetos e no simulador. |
| IX. Security & Privacy by Design | APROVADO | Simulador apenas visual/local (sem `eval`/execução arbitrária), formulário com LGPD, honeypot e sem sucesso falso. |
| X. Acessibilidade (WCAG 2.2 AA) | APROVADO | HTML semântico, foco visível, teclado, `alt`, `prefers-reduced-motion` e fontes legíveis em textos longos. |
| XI. Performance | APROVADO | HTML/CSS enxutos, JS mínimo sob demanda, sprite SVG otimizado e metas Web Vitals definidas. |
| XII. SEO, AEO e GEO | APROVADO | JSON-LD verídico, Open Graph, canonical, `sitemap.xml`, `robots.txt` e URLs semânticas. |
| XIII. Qualidade e Test-First | APROVADO | `tests/test_*.py` criados antes/junto aos módulos + `tools/check.py` no CI. |
| XIV. Observabilidade e Operação | APROVADO | Build determinístico (`build.py`), deploy automatizado via GitHub Actions e documentação operacional. |
| XV. Specification-Driven Development | APROVADO | Fluxo Spec Kit seguido integralmente em português brasileiro. |

*Reavaliação pós-design (Fase 1)*: Nenhuma violação constitucional ou complexidade injustificada identificada nos artefatos `research.md`, `data-model.md`, `contracts/` e `quickstart.md`.

## Project Structure

### Documentation (this feature)

```text
specs/001-ahc-website-v1/
├── plan.md              # Este plano (/speckit-plan)
├── research.md          # Pesquisa técnica e decisões arquiteturais (Fase 0)
├── data-model.md        # Modelo de dados estruturados e validações (Fase 1)
├── quickstart.md        # Guia executável de validação (Fase 1)
├── contracts/           # Contratos de rotas, conteúdo e formulário (Fase 1)
│   ├── routes-and-content.md
│   └── founders-form.md
├── checklists/
│   └── requirements.md
└── tasks.md             # Lista de tarefas (/speckit-tasks — próxima etapa)
```

### Source Code (repository root)

```text
ahc.net.br/
├── build.py                     # Ponto de entrada do gerador estático (dist/ e preview/)
├── generator/                   # Módulos Python stdlib do gerador
│   ├── __init__.py
│   ├── config.py                # Configurações centrais (domínio, rotas, endpoint de formulário)
│   ├── loaders.py               # Leitura e validação de esquemas JSON e fragmentos HTML
│   ├── templates.py             # Layout base, header, footer, SEO/JSON-LD, sprite SVG
│   └── builders.py              # Renderização de home, manifesto, labs, projetos, diário e institucionais
├── data/                        # Metadados estruturados e validados no build
│   ├── labs.json                # 6 áreas de experimentação
│   ├── projects.json            # Catálogo de projetos (suporte até 30 projetos)
│   ├── articles.json            # Artigos reais do Diário de Laboratório
│   └── faq.json                 # Perguntas frequentes (11 itens)
├── content/                     # Fragmentos HTML semânticos desacoplados
│   ├── pages/                   # manifesto, sobre, codigo-de-conduta, privacidade, contato, roadmap
│   ├── projects/                # Documentação técnica em 15 seções por projeto
│   └── articles/                # Corpo editorial dos artigos do Diário
├── parts/                       # Ativos de apresentação do Design System
│   ├── style.css                # Tokens, grid, componentes, acessibilidade e .pixel-art
│   ├── app.js                   # Menu responsivo, filtros do catálogo/diário e cópia de código
│   ├── hardware-lab.js          # Simulador interativo ESP32-C6 / MicroPython (client-side)
│   └── founders-form.js         # Validação acessível e envio/fallback do formulário
├── brand/                       # Identidade visual Amazonian Retrofuturism
│   ├── emblems/                 # Emblema AHC, logo horizontal, ícone simplificado, monocromático
│   ├── favicon/                 # Favicons SVG/ICO/PNG e manifest
│   ├── illustrations/           # Coleção pixel art 16-bit (Belém, labs, bancada, tecnologia amazônica)
│   └── icons/
│       └── sprite.svg           # Sprite SVG de ícones pixelizados e UI
├── tools/                       # Verificadores de qualidade e integridade
│   └── check.py                 # Validação pós-build de links, âncoras, SEO, alt e veracidade
├── tests/                       # Suíte unittest (Test-First)
│   ├── test_schemas.py          # Validação de data/*.json e estados
│   ├── test_build.py            # Testes de geração estática, rotas e SEO
│   └── test_contracts.py        # Verificação de 15 seções, veracidade e contrato de formulário
├── docs/                        # Documentação técnica e institucional
│   ├── architecture.md
│   ├── design-system.md
│   ├── brand-guidelines.md
│   └── adr/
│       └── 0001-static-generator-python.md
├── .github/
│   └── workflows/
│       └── deploy.yml           # CI/CD: unittest + build.py + check.py + GitHub Pages
├── CNAME                        # acaihackerclub.com.br
└── README.md                    # Documentação de execução, testes e deploy
```

**Structure Decision**: Estrutura única modular em Python 3 stdlib (inspirada em `comoabrirmei.com.br`), separando estritamente dados (`data/`), conteúdo (`content/`), apresentação (`parts/`, `brand/`), geração (`generator/`, `build.py`) e verificação (`tests/`, `tools/`).

## Complexity Tracking

> Nenhuma violação constitucional identificada; tabela mantida vazia conforme diretriz do template.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|---|---|---|
| — | — | — |
