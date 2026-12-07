# Modelo de Dados: Açaí Hacker Club — Website v1.0

**Feature**: `001-ahc-website-v1` | **Data**: 2026-12-06

Como o projeto é um site estático sem banco de dados nesta fase, as entidades abaixo definem os esquemas estruturados validados no build (JSON/HTML) e os contratos de estado no cliente.

## 1. ProjetoEducacional (`data/projects.json`)

Representa um projeto educacional exibido no catálogo e em sua página de documentação técnica.

| Campo | Tipo | Obrigatório | Regras de Validação |
|---|---|---|---|
| `slug` | string | Sim | Kebab-case único (`^[a-z0-9-]+$`) |
| `title` | string | Sim | Título claro do experimento |
| `summary` | string | Sim | Resumo curto para card do catálogo |
| `level` | enum | Sim | `Iniciante` \| `Intermediario` \| `Avancado` |
| `technologies` | string[] | Sim | Subconjunto de `MicroPython`, `Arduino`, `ESP32`, `IoT`, `Eletrônica` e afins |
| `components` | string[] | Sim | Lista de componentes físicos necessários |
| `concepts` | string[] | Sim | Conceitos aprendidos no experimento |
| `estimated_time` | string \| null | Não | Opcional; não inventar se desconhecido |
| `status` | enum | Sim | `Proposta` \| `Em desenvolvimento` \| `Simulado` \| `Validado em bancada` \| `Publicado` \| `Depreciado` \| `Arquivado` |
| `cover` | string | Sim | Caminho relativo de asset pixel art ou foto real |
| `cover_alt` | string | Sim | Texto alternativo descritivo para acessibilidade |
| `repository_url` | string \| null | Não | URL real ou `null` (nunca inventar) |
| `board_compatibility` | string | Sim | Modelo específico da placa (ex.: `ESP32-C6 DevKit`) |
| `electrical_warnings` | string[] | Sim | Avisos de tensão, corrente, polaridade e segurança |
| `content_file` | string | Sim | Caminho para fragmento HTML com as 15 seções padrão |

**Transições de Estado (`status`)**:
- `Proposta` → `Em desenvolvimento` → `Simulado` → `Validado em bancada` (exige evidência de teste físico) → `Publicado` → `Depreciado` / `Arquivado`.

## 2. AreaExperimentacao (`data/labs.json`)

Representa uma das 6 trilhas temáticas de experimentação (não instalações físicas).

| Campo | Tipo | Obrigatório | Regras de Validação |
|---|---|---|---|
| `id` | string | Sim | `01` a `06` |
| `slug` | string | Sim | `eletronica-lab`, `esp-lab`, `micropython-lab`, `arduino-lab`, `iot-lab`, `rehack-lab` |
| `title` | string | Sim | Nome oficial da trilha |
| `description` | string | Sim | Descrição clara como trilha temática proposta |
| `technologies` | string[] | Sim | Tecnologias estudadas na área |
| `illustration` | string | Sim | Caminho do asset pixel art/SVG |
| `illustration_alt` | string | Sim | Texto alternativo descritivo |
| `target_filter` | string | Sim | Filtro correspondente no catálogo de projetos |

## 3. ArtigoDiario (`data/articles.json`)

Representa uma publicação real do Diário de Laboratório.

| Campo | Tipo | Obrigatório | Regras de Validação |
|---|---|---|---|
| `slug` | string | Sim | Kebab-case único |
| `title` | string | Sim | Título do artigo |
| `category` | enum | Sim | `Eletrônica` \| `MicroPython` \| `ESP32` \| `Arduino` \| `IoT` \| `Cultura hacker` \| `Reparo` \| `Experimentos` \| `Tecnologia amazônica` |
| `summary` | string | Sim | Resumo editorial |
| `author` | string | Sim | Autoria explícita |
| `updated_at` | string | Sim | Data ISO `YYYY-MM-DD` |
| `cover` | string | Sim | Capa pixel art ou fotografia real |
| `cover_alt` | string | Sim | Texto alternativo |
| `references` | string[] | Sim | Fontes verificáveis |
| `content_file` | string | Sim | Fragmento HTML do artigo |

## 4. EstadoSimulador (Cliente — `AHC Hardware Lab`)

Estado em memória no navegador (sem persistência em servidor):

| Campo | Tipo | Valor Inicial | Limites / Regras |
|---|---|---|---|
| `board` | string | `"ESP32-C6"` | Somente leitura demonstrativa |
| `firmware` | string | `"MicroPython"` | Somente leitura demonstrativa |
| `gpio` | number | `10` | Seleção dentre pinos demonstrativos seguros (`2`, `4`, `5`, `10`, `18`) |
| `ledOn` | boolean | `true` | Alternável manualmente ou por ciclo de simulação |
| `temperatureC` | number | `29.5` | Faixa simulada `15.0` a `45.0` °C |
| `running` | boolean | `true` (`false` se `prefers-reduced-motion`) | Controla ciclo de atualização simulada |
| `telemetryHistory` | number[] | 12 amostras | Atualizado localmente apenas para gráfico demonstrativo |

## 5. ManifestacaoInteresse (Formulário de Membros Fundadores)

Payload validado antes de envio ao endpoint configurado:

| Campo | Tipo | Obrigatório | Validação |
|---|---|---|---|
| `name` | string | Sim | Mínimo 2 caracteres |
| `email` | string | Sim | Formato de e-mail válido |
| `city` | string | Sim | Cidade/UF do interessado |
| `electronics_level` | enum | Sim | `Iniciante` \| `Básico` \| `Intermediário` \| `Avançado` |
| `interest_areas` | string[] | Sim | Pelo menos 1 área selecionada |
| `technologies_to_learn` | string | Não | Texto livre sanitizado |
| `contribution_way` | string | Não | Texto livre sanitizado |
| `availability` | string | Sim | Disponibilidade para encontros |
| `consent` | boolean | Sim | Deve ser `true` (consentimento LGPD explícito) |
| `honeypot` | string | Não | Campo oculto anti-spam; deve permanecer vazio |
