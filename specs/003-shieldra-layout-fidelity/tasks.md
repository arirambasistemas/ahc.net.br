---

description: "Lista de tarefas para refinamento visual e estrutural estilo Shieldra (index-2)"
---

# Tarefas: Fidelidade Estrutural e Refinamento Visual Estilo Shieldra (index-2)

**Input**: Documentos de design em `specs/003-shieldra-layout-fidelity/` (`plan.md`, `spec.md`, `research.md`, `quickstart.md`)

**Organização**: Tarefas agrupadas por história de usuário, com abordagem Test-First (`Red → Green → Refactor`).

## Formato: `[ID] [P?] [Story?] Descrição com caminho de arquivo`

---

## Phase 1: Foundational (Testes de Estrutura e Veracidade)

**Purpose**: Garantir testes que validem a estrutura refinada e a ausência de regressões de veracidade.

- [X] T001 Criar testes estruturais para classes/seções estilo Shieldra (Hero em camadas, selo verídico no Manifesto, cards numerados, destaque central em Participação e ausência de verde neon dominante) em `tests/test_shieldra_layout.py` (Test-First)

---

## Phase 2: User Story 1 - Hero em Camadas, Header e Hardware Lab Console (Priority: P1) 🎯 MVP

**Goal**: Refinar a primeira dobra (topbar, header, Hero com grade CSS sutil + pílula + moldura do emblema AHC e Hardware Lab console).

**Independent Test**: Inspecionar a primeira dobra em desktop e mobile validando contraste, alinhamento, pílula do Hero e painel Hardware Lab.

- [X] T002 [US1] Refinar estilos de `.topbar`, `.site-header`, `.hero` (grade tecnológica CSS sutil, `.eyebrow-pill`, `.hero-emblem-card` com moldura e glow sutil) e `.lab-panel` (cabeçalho de console) em `parts/style.css`
- [X] T003 [US1] Atualizar marcação do Hero (`.eyebrow-pill`, estrutura de emblema) e barra superior do console no **AHC Hardware Lab** em `generator/builders.py`

---

## Phase 3: User Story 2 - Ritmo Editorial, Cards Numerados e Grid Equilibrado (Priority: P1)

**Goal**: Elevar o acabamento das seções Ecossistema, Manifesto (2 colunas + selo flutuante verídico), Princípios (grid responsivo respirado), Áreas (`01`–`06`), Modelo de Participação (destaque central), Diário e FAQ.

**Independent Test**: Percorrer todas as seções da Home verificando alinhamento uniforme, ausência de colunas espremidas e hover/foco consistentes.

- [X] T004 [US2] Refinar estilos de `.eco-strip`, `.manifesto-frame` + `.floating-badge`, `.principles-grid` (substituindo `.grid-5` apertado), `.service-card` (cards `01`–`06`), `.card-featured` (destaque central no Modelo de Participação), `.faq-list` e `.cta-night` em `parts/style.css`
- [X] T005 [US2] Atualizar marcação HTML de Manifesto (selo flutuante `Belém · PA — Comunidade em Formação` + lista de pilares), Princípios, Áreas (`01`–`06` com rodapé de ação `→`) e Modelo de Participação (`.card-featured` em `Associados`) em `generator/builders.py`

---

## Phase 4: User Story 3 & Polish - Acessibilidade, Responsividade e Validação Final (Priority: P1)

**Goal**: Garantir responsividade sem estouro horizontal, acessibilidade WCAG 2.2 AA e aprovação em todos os testes e verificadores.

**Independent Test**: Executar toda a suíte de testes e verificadores pós-build em `dist/` e `preview/`.

- [X] T006 [US3] Garantir regras responsivas (`<= 980px` e `<= 760px`) e `prefers-reduced-motion` para os novos componentes em `parts/style.css`
- [X] T007 Executar `python3 -m unittest discover -s tests -p "test_*.py" -v`, `python3 build.py`, `python3 build.py --preview`, `python3 tools/check.py dist` e `python3 tools/check.py preview`
