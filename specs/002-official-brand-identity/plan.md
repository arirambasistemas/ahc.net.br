# Plano de Implementação: Adoção da Identidade Visual Oficial do Açaí Hacker Club

**Branch**: `002-official-brand-identity` | **Data**: 2026-12-06 | **Spec**: [spec.md](file:///Users/thalysonwilker/Projects/Ariramba/ahc.net.br/specs/002-official-brand-identity/spec.md)

**Input**: `specs/002-official-brand-identity/spec.md` e pacote oficial `AHC_identidade_visual.zip`.

## Summary

Substituir integralmente os emblemas, logos e favicons prototipados na v1 pelos ativos oficiais do pacote `AHC_identidade_visual.zip`, atualizando templates (`generator/templates.py`, `generator/builders.py`), manifesto web (`site.webmanifest`), CSS (tamanhos mínimos e nitidez pixel art), documentação da marca (`docs/brand-guidelines.md`) e testes automatizados.

## Technical Context

**Language/Version**: Python 3.10+, HTML5, CSS3, SVG/PNG

**Primary Dependencies**: Nenhuma dependência externa (apenas biblioteca padrão do Python 3)

**Storage**: Arquivos estáticos versionados em `brand/`

**Testing**: `unittest` + `tools/check.py`

**Target Platform**: Web estática (`dist/` e `preview/`)

**Project Type**: Aplicação web estática institucional

**Performance Goals**: Manter LCP < 2,5 s e zero CLS nos logos/emblemas (atributos `width`/`height` explícitos)

**Constraints**: Não redimensionar emblema principal abaixo de `192px` de largura nem emblema social abaixo de `64px`; preservar nitidez com `.pixel-art`

**Scale/Scope**: Todos os ativos da marca em `brand/`, templates HTML e documentação da marca

## Constitution Check

| Princípio / Gate | Status | Verificação |
|---|---|---|
| III. Identidade Amazônica | APROVADO | Adoção integral da arte oficial do emblema AHC e variantes. |
| VI. Design System | APROVADO | Tamanhos mínimos, proporções e nitidez pixel art preservados. |
| X. Acessibilidade | APROVADO | Textos alternativos descritivos mantidos em todas as imagens da marca. |
| XI. Performance | APROVADO | SVGs leves no layout + dimensões explícitas para evitar CLS. |
| XIII. Test-First | APROVADO | Testes atualizados/criados em `tests/test_brand_identity.py` antes da troca. |

## Project Structure

### Documentation (this feature)

```text
specs/002-official-brand-identity/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── brand-assets.md
├── checklists/
│   └── requirements.md
└── tasks.md
```

### Source Code (repository root)

```text
brand/
├── AHC_prancha_identidade_visual.png
├── emblems/
│   ├── ahc-emblem.svg
│   ├── ahc-emblem.png
│   ├── ahc-logo-horizontal.svg
│   ├── ahc-social.svg
│   └── ahc-social-1024.png
├── favicon/
│   ├── favicon.ico
│   ├── favicon.svg
│   ├── favicon-16.png
│   ├── favicon-32.png
│   ├── favicon-48.png
│   ├── favicon-64.png
│   ├── favicon-128.png
│   ├── apple-touch-icon-180.png
│   ├── icon-192.png
│   ├── icon-512.png
│   └── site.webmanifest
├── monochrome/
├── transparent/
└── production/
```

**Structure Decision**: Organização direta em `brand/` mantendo `generator/templates.py`, `generator/builders.py` e `build.py` apontando para os nomes canônicos oficiais.

## Complexity Tracking

> Nenhuma violação constitucional identificada.
