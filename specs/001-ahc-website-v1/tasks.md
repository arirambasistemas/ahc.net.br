---

description: "Lista de tarefas ordenada por dependências para implementação do Açaí Hacker Club — Website v1.0"
---

# Tarefas: Açaí Hacker Club — Website v1.0

**Input**: Documentos de design em `specs/001-ahc-website-v1/` (`plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`)

**Organização**: As tarefas estão agrupadas por história de usuário para permitir implementação e validação independentes, seguindo a abordagem Test-First (`Red → Green → Refactor`) definida na Constituição (`v1.0.0`).

## Formato: `[ID] [P?] [Story?] Descrição com caminho de arquivo`

- **[P]**: Pode ser executada em paralelo (arquivos distintos, sem dependências pendentes)
- **[Story]**: História de usuário associada (`US1` a `US5`, apenas nas fases de histórias)

---

## Phase 1: Setup (Infraestrutura Compartilhada)

**Purpose**: Inicialização da estrutura modular do repositório e documentação de decisão arquitetural.

- [X] T001 Criar estrutura de diretórios `generator/`, `data/`, `content/pages/`, `content/projects/`, `content/articles/`, `parts/`, `brand/emblems/`, `brand/favicon/`, `brand/illustrations/`, `brand/icons/`, `tools/`, `tests/` e `docs/adr/` na raiz do repositório
- [X] T002 [P] Criar `.gitignore` (ignorando `dist/`, `preview/`, `__pycache__/`, `.DS_Store`) e `CNAME` com `acaihackerclub.com.br` na raiz do repositório
- [X] T003 [P] Registrar ADR inicial do gerador estático em Python 3 stdlib em `docs/adr/0001-static-generator-python.md`

---

## Phase 2: Foundational (Pré-requisitos Bloqueantes)

**Purpose**: Núcleo do gerador estático, Design System, identidade da marca e testes base que sustentam todas as histórias de usuário.

**⚠️ CRITICAL**: Nenhuma história de usuário deve iniciar antes da conclusão desta fase.

- [X] T004 Criar testes base de carregamento, validação de esquemas e geração de rotas em `tests/test_schemas.py` e `tests/test_build.py` (Test-First)
- [X] T005 Implementar configurações centrais (domínio, metadados, rotas, `FOUNDERS_FORM_ENDPOINT`) em `generator/config.py`
- [X] T006 Implementar carregadores e validadores de JSON/HTML em `generator/loaders.py`
- [X] T007 Implementar layout base HTML5, cabeçalho, rodapé, injeção de sprite SVG sob demanda e gerador de JSON-LD/Open Graph em `generator/templates.py`
- [X] T008 Implementar ponto de entrada CLI (`dist/` e `--preview`) em `build.py`
- [X] T009 [P] Implementar Design System completo (paleta oficial, tipografias, grid, botões, cards, `.pixel-art` restrito, `prefers-reduced-motion` e foco visível WCAG 2.2 AA) em `parts/style.css`
- [X] T010 [P] Criar variantes da marca AHC (emblema institucional, logo horizontal, ícone simplificado, versão monocromática) em `brand/emblems/` e sprite de ícones em `brand/icons/sprite.svg`
- [X] T011 [P] Criar favicons e `site.webmanifest` em `brand/favicon/`
- [X] T012 [P] Implementar scripts base (menu responsivo acessível e botão de cópia de código) em `parts/app.js`

**Checkpoint**: Fundação pronta — execução de `python3 build.py` gera estrutura base válida e `unittest` executa.

---

## Phase 3: User Story 1 - Conhecer o Açaí Hacker Club e sua Identidade Amazônica (Priority: P1) 🎯 MVP

**Goal**: Entregar a landing page institucional e `/manifesto/` com identidade *Amazonian Retrofuturism* e veracidade sobre a fase atual da comunidade.

**Independent Test**: Acessar `/` e `/manifesto/` em desktop e mobile, validando barra superior (`COMUNIDADE EM FORMAÇÃO`), Hero, manifesto, 10 princípios, visão conceitual do laboratório, FAQ, CTA final, rodapé e navegação por teclado.

- [X] T013 [P] [US1] Escrever testes para renderização da home, `/manifesto/`, hierarquia de títulos e veracidade institucional em `tests/test_us1_home_manifesto.py`
- [X] T014 [P] [US1] Criar ilustrações SVG/pixel art de Belém ao pôr do sol, Belém noturna, bancada de eletrônica e visão conceitual do laboratório coletivo em `brand/illustrations/`
- [X] T015 [P] [US1] Criar base das 11 perguntas frequentes refletindo a fase atual em `data/faq.json` e texto integral do manifesto em `content/pages/manifesto.html`
- [X] T016 [US1] Implementar renderização das seções institucionais da home (barra superior, header, hero, ecossistema tecnológico, manifesto, 10 princípios, visão conceitual do laboratório, FAQ, CTA final e footer) e rota `/manifesto/` em `generator/builders.py`

**Checkpoint**: MVP funcional — User Story 1 pode ser compilada e validada de forma independente.

---

## Phase 4: User Story 2 - Explorar o Simulador Interativo de Hardware Lab (Priority: P1)

**Goal**: Permitir que visitantes interajam com o painel demonstrativo **AHC Hardware Lab** (ESP32-C6 + MicroPython) no navegador com segurança e clareza de simulação.

**Independent Test**: Manipular controles de LED virtual, temperatura simulada, seleção de GPIO, play/pause e cópia de código na seção **AHC Hardware Lab** da home.

- [X] T017 [P] [US2] Escrever testes de presença e marcação segura/acessível do painel Hardware Lab em `tests/test_us2_hardware_lab.py`
- [X] T018 [P] [US2] Criar ilustração em pixel art/SVG do ESP32-C6 conectado a sensores e LEDs em `brand/illustrations/esp32-c6-lab.svg`
- [X] T019 [US2] Implementar lógica client-side do simulador para `EstadoSimulador.board`, `EstadoSimulador.firmware`, `EstadoSimulador.gpio`, `EstadoSimulador.ledOn`, `EstadoSimulador.temperatureC`, `EstadoSimulador.running` e `EstadoSimulador.telemetryHistory` (conforme `data-model.md`) em `parts/hardware-lab.js`
- [X] T020 [US2] Integrar seção HTML semântica do **AHC Hardware Lab** (terminal MicroPython, aviso de simulação e adaptação de GPIO) em `generator/builders.py`

**Checkpoint**: User Story 2 funcional e testável de forma independente na página inicial.

---

## Phase 5: User Story 3 - Manifestar Interesse como Membro Fundador ou Parceiro (Priority: P1)

**Goal**: Disponibilizar formulário de **Membros Fundadores** validado e seção de **Parcerias**, respeitando LGPD e sem simular sucesso quando não houver backend configurado.

**Independent Test**: Preencher e validar o formulário de Membros Fundadores com dados inválidos/válidos e verificar comportamento honesto conforme `contracts/founders-form.md`.

- [X] T021 [P] [US3] Escrever testes de contrato do formulário e presença de avisos LGPD/parcerias em `tests/test_us3_founders_form.py`
- [X] T022 [US3] Implementar validação acessível e envio/fallback honesto para `ManifestacaoInteresse.name`, `ManifestacaoInteresse.email`, `ManifestacaoInteresse.city`, `ManifestacaoInteresse.electronics_level`, `ManifestacaoInteresse.interest_areas`, `ManifestacaoInteresse.technologies_to_learn`, `ManifestacaoInteresse.contribution_way`, `ManifestacaoInteresse.availability`, `ManifestacaoInteresse.consent` e `ManifestacaoInteresse.honeypot` (conforme `data-model.md` e `contracts/founders-form.md`) em `parts/founders-form.js`
- [X] T023 [US3] Integrar seções de **Membros Fundadores** e **Parcerias** na landing page em `generator/builders.py`

**Checkpoint**: User Stories 1, 2 e 3 (todas P1) completas e testáveis.

---

## Phase 6: User Story 4 - Navegar pelo Catálogo de Projetos, Documentação Técnica e Laboratórios (Priority: P2)

**Goal**: Entregar as 6 áreas de experimentação (`/laboratorios/`), catálogo filtrável de projetos (`/projetos/`) e documentação técnica em 15 seções (`/projetos/<slug>/`).

**Independent Test**: Filtrar projetos por nível/tecnologia em `/projetos/` e navegar pelas 15 seções e avisos de segurança elétrica em `/projetos/<slug>/`.

- [X] T024 [P] [US4] Escrever testes de esquema das 6 áreas, catálogo e contrato das 15 seções em `tests/test_us4_projects_labs.py`
- [X] T025 [P] [US4] Criar catálogo das 6 trilhas para `AreaExperimentacao.id`, `AreaExperimentacao.slug`, `AreaExperimentacao.title`, `AreaExperimentacao.description`, `AreaExperimentacao.technologies`, `AreaExperimentacao.illustration`, `AreaExperimentacao.illustration_alt` e `AreaExperimentacao.target_filter` (conforme `data-model.md`) em `data/labs.json`
- [X] T026 [P] [US4] Criar metadados de projetos iniciais reais/demonstrativos para `ProjetoEducacional.slug`, `ProjetoEducacional.title`, `ProjetoEducacional.summary`, `ProjetoEducacional.level`, `ProjetoEducacional.technologies`, `ProjetoEducacional.components`, `ProjetoEducacional.concepts`, `ProjetoEducacional.estimated_time`, `ProjetoEducacional.status`, `ProjetoEducacional.cover`, `ProjetoEducacional.cover_alt`, `ProjetoEducacional.repository_url`, `ProjetoEducacional.board_compatibility`, `ProjetoEducacional.electrical_warnings` e `ProjetoEducacional.content_file` (conforme `data-model.md`) em `data/projects.json`
- [X] T027 [P] [US4] Criar documentação técnica inicial com as 15 seções padrão (`contracts/routes-and-content.md`) em `content/projects/pisca-led-esp32-c6.html`
- [X] T028 [US4] Implementar filtros client-side por nível e tecnologia (com estado vazio acessível) em `parts/app.js`
- [X] T029 [US4] Implementar renderização das rotas `/laboratorios/`, `/projetos/` e `/projetos/<slug>/` (com índice lateral e destaque na home) em `generator/builders.py`

**Checkpoint**: User Story 4 funcional e testável de forma independente.

---

## Phase 7: User Story 5 - Ler o Diário de Laboratório e Conteúdos Institucionais (Priority: P3)

**Goal**: Publicar o Diário de Laboratório (`/diario/`), seções de Tecnologia Amazônica, Roadmap em 4 fases (`/roadmap/`), Modelo de Participação e páginas institucionais de apoio.

**Independent Test**: Navegar por `/diario/`, filtrar categorias, abrir artigo real e acessar `/roadmap/`, `/sobre/`, `/codigo-de-conduta/`, `/politica-de-privacidade/`, `/contato/` e `/404.html`.

- [X] T030 [P] [US5] Escrever testes de esquema do Diário, rotas institucionais, `sitemap.xml` e `robots.txt` em `tests/test_us5_diary_institutional.py`
- [X] T031 [P] [US5] Criar catálogo de artigos reais para `ArtigoDiario.slug`, `ArtigoDiario.title`, `ArtigoDiario.category`, `ArtigoDiario.summary`, `ArtigoDiario.author`, `ArtigoDiario.updated_at`, `ArtigoDiario.cover`, `ArtigoDiario.cover_alt`, `ArtigoDiario.references` e `ArtigoDiario.content_file` (conforme `data-model.md`) em `data/articles.json` e artigo inaugural em `content/articles/nascimento-acai-hacker-club.html`
- [X] T032 [P] [US5] Criar páginas institucionais (`sobre.html`, `codigo-de-conduta.html`, `politica-de-privacidade.html`, `contato.html`, `roadmap.html`) em `content/pages/`
- [X] T033 [US5] Implementar renderização das seções **Tecnologia Amazônica**, **Roadmap**, **Modelo de Participação** e **Diário de Laboratório** na home, além das rotas `/diario/`, `/diario/<slug>/`, `/roadmap/`, `/sobre/`, `/codigo-de-conduta/`, `/politica-de-privacidade/`, `/contato/`, `/404.html`, `/sitemap.xml` e `/robots.txt` em `generator/builders.py`

**Checkpoint**: Todas as 5 histórias de usuário completas e testáveis.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Verificação automatizada de qualidade, CI/CD, documentação técnica e validação final ponta a ponta.

- [X] T034 Implementar verificador pós-build de links, âncoras, SEO, `alt` e veracidade institucional em `tools/check.py`
- [X] T035 [P] Configurar pipeline de CI/CD (`unittest` + `build.py` + `tools/check.py dist` + GitHub Pages) em `.github/workflows/deploy.yml`
- [X] T036 [P] Escrever documentação de arquitetura, Design System, guia da marca e uso do projeto em `docs/architecture.md`, `docs/design-system.md`, `docs/brand-guidelines.md` e `README.md`
- [X] T037 Executar validação completa descrita em `specs/001-ahc-website-v1/quickstart.md` (`unittest`, `build.py`, `build.py --preview`, `tools/check.py dist`)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)** → sem dependências; inicia imediatamente.
- **Foundational (Phase 2)** → depende da Phase 1; bloqueia todas as histórias (`US1` a `US5`).
- **User Stories (Phases 3–7)** → dependem da Phase 2; podem ser executadas sequencialmente por prioridade (`US1` → `US2` → `US3` → `US4` → `US5`) ou em paralelo após a Phase 2.
- **Polish (Phase 8)** → depende da conclusão das histórias desejadas.

### Parallel Opportunities

- Na **Phase 2**: `T009`, `T010`, `T011` e `T012` podem rodar em paralelo após `T005`/`T007`.
- Em cada **User Story**: os arquivos de teste, ilustrações SVG e arquivos de dados/conteúdo (`[P]`) podem ser criados em paralelo antes da integração em `generator/builders.py`.

### Parallel Example: User Story 1

```bash
# Lançar em paralelo antes de T016:
- T013 [P] [US1] tests/test_us1_home_manifesto.py
- T014 [P] [US1] brand/illustrations/ (Belém pôr do sol, noturna, bancada, laboratório conceitual)
- T015 [P] [US1] data/faq.json e content/pages/manifesto.html
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Concluir Phase 1 (Setup) e Phase 2 (Foundational).
2. Concluir Phase 3 (`US1` — Landing page institucional + `/manifesto/`).
3. **PARAR e VALIDAR**: executar `unittest`, `build.py` e `tools/check.py dist`.

### Incremental Delivery

1. Setup + Foundational → base pronta.
2. `US1` (MVP institucional) → `US2` (Hardware Lab interativo) → `US3` (Membros Fundadores e Parcerias) → `US4` (Projetos + Documentação 15 seções + Labs) → `US5` (Diário + Institucionais) → Phase 8 (CI/CD + Docs + Quickstart).
