---

description: "Lista de tarefas para adoção da Identidade Visual Oficial do Açaí Hacker Club"
---

# Tarefas: Adoção da Identidade Visual Oficial (AHC)

**Input**: Documentos de design em `specs/002-official-brand-identity/` (`plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/brand-assets.md`, `quickstart.md`)

**Organização**: Tarefas agrupadas por história de usuário, com abordagem Test-First (`Red → Green → Refactor`).

## Formato: `[ID] [P?] [Story?] Descrição com caminho de arquivo`

---

## Phase 1: Setup (Extração e Organização do Pacote Oficial)

**Purpose**: Extrair e organizar os ativos oficiais de `AHC_identidade_visual.zip` em `brand/`.

- [X] T001 Criar diretórios `brand/monochrome/`, `brand/transparent/` e `brand/production/` na raiz do repositório
- [X] T002 Extrair ativos oficiais de `AHC_identidade_visual.zip` (`01_emblema_principal/`, `02_emblema_redes_sociais/`, `03_logo_horizontal/`, `04_favicon/`, `05_monocromatica/`, `06_fundo_transparente/`, `07_producao/` e `AHC_prancha_identidade_visual.png`) para `brand/` mantendo os protótipos apenas até a troca nos templates

---

## Phase 2: Foundational (Testes Base de Contrato da Marca)

**Purpose**: Garantir testes que validem a presença dos ativos oficiais e ausência dos protótipos antes da troca.

**⚠️ CRITICAL**: Executar os testes antes de concluir as histórias.

- [X] T003 Criar testes de contrato para emblema principal, logo horizontal, emblema social, favicons multi-resolução, `apple-touch-icon-180.png`, `site.webmanifest` e `og:image` oficial em `tests/test_brand_identity.py` (Test-First)

**Checkpoint**: Suíte de testes da marca pronta para validar as histórias.

---

## Phase 3: User Story 1 - Substituir Emblemas e Logos Prototipados pela Identidade Visual Oficial (Priority: P1) 🎯 MVP

**Goal**: Exibir o emblema principal oficial (`192×176` / SVG), logo horizontal oficial e emblema simplificado oficial (`64×64` / SVG) no Hero, cabeçalho e rodapé.

**Independent Test**: Verificar na Home e páginas internas que `ahc-emblem.svg`, `ahc-logo-horizontal.svg` e `ahc-social.svg` oficiais são renderizados com nitidez e tamanhos mínimos respeitados (`>= 192px` e `>= 64px`).

- [X] T004 [US1] Mapear emblema principal oficial (`ahc-emblem.svg`, `ahc-emblem.png`), logo horizontal transparente (`ahc-logo-horizontal.svg`) e emblema social (`ahc-social.svg`, `ahc-social-1024.png`) em `brand/emblems/` conforme `data-model.md` (`VarianteMarcaOficial`)
- [X] T005 [US1] Atualizar `render_header` e `render_footer` para usar `ahc-logo-horizontal.svg` e `ahc-social.svg` (`width="64" height="64"`) em `generator/templates.py`
- [X] T006 [US1] Atualizar `_render_hero` para exibir `ahc-emblem.svg` com dimensões proporcionais (`width="288" height="264"`, respeitando mínimo de `192px`) em `generator/builders.py`
- [X] T007 [US1] Ajustar estilos de `.brand-link img` e `.hero-emblem-card img` para preservar proporções e renderização `.pixel-art` em `parts/style.css`

**Checkpoint**: Emblema principal, logo horizontal e emblema social oficiais ativos e validados.

---

## Phase 4: User Story 2 - Disponibilizar Favicons, Ícones de Dispositivo e Manifesto Oficiais (Priority: P1)

**Goal**: Substituir integralmente os favicons prototipados pelos favicons oficiais (`16` a `512px`, `.ico`, `.svg`, `apple-touch-icon-180.png`) e atualizar `site.webmanifest` e `og:image`.

**Independent Test**: Verificar no `<head>` gerado e na raiz de `dist/` todos os ícones e o manifesto conforme `contracts/brand-assets.md`.

- [X] T008 [US2] Atualizar `brand/favicon/site.webmanifest` referenciando `icon-192.png` e `icon-512.png` com paleta `#0D1626`
- [X] T009 [US2] Atualizar tags `<link rel="icon">`, `<link rel="apple-touch-icon">` e `<meta property="og:image">` (para `assets/emblems/ahc-social-1024.png`) em `generator/templates.py`

**Checkpoint**: Favicons, PWA icons, Apple Touch Icon e Open Graph oficiais ativos em todas as páginas.

---

## Phase 5: User Story 3 - Consolidar Pacote Oficial e Atualizar Diretrizes da Marca (Priority: P2)

**Goal**: Remover arquivos prototipados obsoletos e atualizar `docs/brand-guidelines.md` com o catálogo oficial, paleta e regras de escala.

**Independent Test**: Verificar remoção de `ahc-icon.svg` e `ahc-mono.svg`, integridade do build e documentação atualizada.

- [X] T010 [P] [US3] Remover ativos prototipados obsoletos (`brand/emblems/ahc-icon.svg` e `brand/emblems/ahc-mono.svg`)
- [X] T011 [P] [US3] Atualizar `docs/brand-guidelines.md` com catálogo completo das variantes oficiais, tamanhos mínimos (`192px` / `64px` / `16px`), escala em múltiplos inteiros e paleta oficial

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Validação completa ponta a ponta conforme `quickstart.md`.

- [X] T012 Executar `python3 -m unittest discover -s tests -p "test_*.py" -v`, `python3 build.py`, `python3 build.py --preview`, `python3 tools/check.py dist` e `python3 tools/check.py preview`

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** → **Phase 2 (Foundational)** → **Phases 3 & 4 (P1)** → **Phase 5 (P2)** → **Phase 6 (Validação)**.
- `T010` e `T011` podem rodar em paralelo após `T005`/`T006`.
