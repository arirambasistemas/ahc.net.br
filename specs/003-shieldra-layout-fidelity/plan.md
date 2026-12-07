# Plano de Implementação: Fidelidade Estrutural e Refinamento Visual Estilo Shieldra (index-2)

**Branch**: `003-shieldra-layout-fidelity` | **Data**: 2026-12-06 | **Spec**: [spec.md](file:///Users/thalysonwilker/Projects/Ariramba/ahc.net.br/specs/003-shieldra-layout-fidelity/spec.md)

## Summary

Refinar a camada de apresentação (`parts/style.css`) e a estrutura de componentes HTML (`generator/builders.py`, `generator/templates.py`) para alcançar paridade visual e de ritmo editorial com a referência Shieldra (`index-2`), preservando integralmente a paleta oficial do AHC, a fonte `Work Sans`, os ativos oficiais da marca e a veracidade constitucional.

## Technical Context

**Language/Version**: Python 3.10+, HTML5, CSS3 moderno

**Primary Dependencies**: Nenhuma dependência externa

**Storage**: N/A (herda `data/` e `content/` de `001-ahc-website-v1`)

**Testing**: `unittest` + `tools/check.py`

**Target Platform**: Web estática (`dist/` e `preview/`)

**Project Type**: Refinamento de UI/Design System em aplicação web estática

**Performance Goals**: Manter zero requisições adicionais (padrões de grade e glows em CSS puro) e zero CLS

**Constraints**: Não copiar recursos/textos proprietários do Shieldra; manter WCAG 2.2 AA e `prefers-reduced-motion`

**Scale/Scope**: `parts/style.css`, `generator/builders.py`, `generator/templates.py` e `tests/test_shieldra_layout.py`

## Constitution Check

| Princípio / Gate | Status | Verificação |
|---|---|---|
| I. Veracidade Institucional | APROVADO | Selos e cards sem métricas, anos ou preços fictícios. |
| III. Identidade Amazônica | APROVADO | Paleta AHC e emblema oficial preservados sem verde neon. |
| VI. Design System | APROVADO | Fonte `Work Sans` (`v1.0.1`), espaçamento e hierarquia aprimorados. |
| X. Acessibilidade | APROVADO | Contraste AA, foco visível e `prefers-reduced-motion` mantidos. |
| XIII. Test-First | APROVADO | Testes estruturais adicionados em `tests/test_shieldra_layout.py`. |

## Project Structure

```text
specs/003-shieldra-layout-fidelity/
├── plan.md
├── research.md
├── quickstart.md
├── checklists/
│   └── requirements.md
└── tasks.md
```

**Arquivos modificados no repositório**:
- `parts/style.css` (camadas de Hero, grade CSS sutil, pílulas, cards numerados, selo flutuante, card em destaque, acordeão FAQ e responsividade)
- `generator/builders.py` (classes e estrutura refinada das seções da Home)
- `generator/templates.py` (acabamento de header/topbar/footer)
- `tests/test_shieldra_layout.py` (validação das classes/estruturas e ausência de regressões)

## Complexity Tracking

> Nenhuma violação constitucional identificada.
