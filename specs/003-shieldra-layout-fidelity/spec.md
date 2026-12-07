# Especificação de Funcionalidade: Fidelidade Estrutural e Refinamento Visual Estilo Shieldra (index-2)

**Feature Branch**: `003-shieldra-layout-fidelity`

**Created**: 2026-12-06

**Status**: Draft

**Input**: Descrição do usuário: "Preciso de um site muito próximo de https://html.themiverse.com/shieldra-demo/index-2.html"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Vivenciar a Composição Visual de Alto Impacto no Hero, Barra Superior e Cabeçalho (Priority: P1)

Um visitante acessa a página inicial do Açaí Hacker Club e encontra uma experiência visual com o mesmo nível de acabamento, ritmo, contraste, hierarquia tipográfica e composição em camadas da referência estrutural Shieldra (`index-2`), porém construída integralmente com a identidade oficial do AHC, paleta amazônica e fonte `Work Sans`.

**Why this priority**: A primeira dobra (barra superior, cabeçalho, Hero e painel interativo logo abaixo) define a percepção imediata de qualidade profissional e fidelidade à referência.

**Independent Test**: Abrir a página inicial em desktop (`1280px+`) e mobile (`375px`), verificando o alinhamento do cabeçalho, a composição assimétrica do Hero com fundo atmosférico, pílula identificadora, headline de alto impacto, botões duplos, emblema oficial AHC em destaque com moldura luminosa sutil e transição natural para o painel AHC Hardware Lab.

**Acceptance Scenarios**:

1. **Given** um visitante acessando `/` em desktop ou dispositivo móvel, **When** a página inicial carrega, **Then** o Hero apresenta fundo atmosférico em camadas (paisagem de Belém + grade tecnológica sutil + gradiente de leitura), pílula identificadora no topo, headline principal com peso forte e palavra-chave destacada em dourado, botões de ação bem espaçados e o emblema oficial AHC em cartão de destaque sem cortes ou distorções.
2. **Given** um visitante rolando a página logo após o Hero, **When** visualiza a seção **AHC Hardware Lab**, **Then** o painel assume estética de console/dashboard de tecnologia de ponta (inspirado no dashboard do Shieldra), com cartões de status alinhados, bordas sutis, telemetria visual clara e terminal interativo.

---

### User Story 2 - Navegar por Seções com Ritmo Editorial, Cards Numerados e Grid Equilibrado (Priority: P1)

Um visitante percorre as seções da página inicial — Ecossistema Tecnológico, Manifesto (About Us em 2 colunas), Princípios, Áreas de Experimentação (cards numerados `01` a `06`), Catálogo de Projetos, Roadmap, Modelo de Participação (3 colunas com destaque central), Diário de Laboratório, Parcerias, FAQ e CTA final — percebendo espaçamento generoso, alinhamento consistente e microinterações refinadas em cada bloco.

**Why this priority**: Na versão atual, algumas seções têm densidade desigual (como 5 colunas apertadas nos princípios ou cards muito simples); aproximar o ritmo visual do Shieldra eleva toda a página ao padrão editorial desejado.

**Independent Test**: Inspecionar todas as seções da Home verificando alternância rítmica de fundos, cabeçalhos de seção centralizados ou alinhados conforme o padrão de cada bloco, cards com ícones/numeração em destaque, hover suave com borda dourada, e ausência de colunas espremidas em qualquer largura de tela.

**Acceptance Scenarios**:

1. **Given** um visitante visualizando as seções **Manifesto** e **Parcerias**, **When** observa o layout em desktop, **Then** encontra composição em duas colunas equilibradas, com selo flutuante verídico na imagem (ex.: `Belém · PA — Comunidade em Formação`, sem inventar anos ou métricas) e lista de pontos com marcadores visuais claros.
2. **Given** um visitante visualizando **Áreas de Experimentação** (`01`–`06`), **Princípios da Cultura Hacker** (`01`–`10`) e **Modelo de Participação** (3 cards), **When** passa o cursor ou foca com o teclado nos cards, **Then** os cards exibem numeração de destaque, ícones consistentes, elevação/borda dourada sutil no hover/foco e o card central do Modelo de Participação recebe destaque visual sutil (sem preços ou promessas falsas).

---

### User Story 3 - Preservar Identidade AHC, Acessibilidade e Veracidade sob o Padrão Visual Shieldra (Priority: P1)

Mesmo adotando a estrutura, o polimento e a hierarquia visual próximos ao Shieldra `index-2`, o site preserva integralmente a paleta azul-marinho/dourado/roxo açaí/pôr do sol, a fonte `Work Sans`, os emblemas oficiais do AHC, a acessibilidade WCAG 2.2 AA e a veracidade institucional.

**Why this priority**: A Constituição (`NON-NEGOTIABLE`) proíbe copiar a identidade corporativa do Shieldra (verde neon, temática de segurança cibernética) ou inventar métricas/sede.

**Independent Test**: Auditar o site gerado confirmando zero uso de verde neon dominante, zero métricas falsas de clientes/projetos e aprovação completa nos testes automatizados e verificador pós-build.

**Acceptance Scenarios**:

1. **Given** o site atualizado visualmente, **When** são verificados os textos, paletas e metadados, **Then** nenhum recurso proprietário ou texto corporativo do Shieldra é copiado, a paleta oficial AHC e a fonte `Work Sans` são mantidas em todo o site e 100% dos testes e verificadores de integridade passam.

---

### Edge Cases

- O que acontece em telas médias (`768px`–`1024px`) e pequenas (`320px`–`480px`)? Os grids de 3 e 2 colunas devem colapsar de forma fluida sem estouro horizontal nem sobreposição de selos flutuantes sobre textos.
- O que acontece quando `prefers-reduced-motion` está ativo? Transições de elevação, pulsação de indicadores e animações sutis de fundo são desativadas.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: A página inicial DEVE reproduzir a organização visual, o ritmo de espaçamentos, o contraste entre seções e a hierarquia de componentes inspirados no Shieldra `index-2`, mantendo integralmente a paleta institucional do Açaí Hacker Club, a fonte `Work Sans` e os ativos oficiais da marca.
- **FR-002**: O **Hero** DEVE apresentar composição em camadas (fundo atmosférico + grade sutil de circuito + gradiente escuro de legibilidade), pílula superior estilizada, headline de alto contraste, botões de ação duplos e cartão visual de destaque para o emblema oficial do AHC.
- **FR-003**: A faixa **Ecossistema Tecnológico** DEVE ser apresentada como barra de confiança horizontal polida com ícones/chips uniformes e alinhados.
- **FR-004**: A seção **Manifesto** (equivalente ao *About Us* do Shieldra) DEVE usar layout em 2 colunas com imagem em destaque acompanhada de selo informativo verídico (sem números fictícios), lista de pilares com marcadores e botões de ação.
- **FR-005**: As seções **Princípios da Cultura Hacker** (`01`–`10`) e **Áreas de Experimentação** (`01`–`06`) DEVEM utilizar cards com numeração destacada, bordas superiores/laterais de acento, alinhamento uniforme de alturas e links de ação com seta/ícone.
- **FR-006**: A seção **Modelo de Participação** DEVE apresentar 3 cards em grade equilibrada com destaque visual no card central (`Associados`), mantendo explicitamente a ausência de preços e pagamentos nesta fase.
- **FR-007**: O **Rodapé**, o **FAQ** em acordeão e o **CTA Final** DEVEM apresentar acabamento visual consistente (alinhamento, divisórias sutis, botões e contraste), respeitando acessibilidade WCAG 2.2 AA e `prefers-reduced-motion`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% das seções da página inicial mantêm alinhamento visual uniforme, sem estouro horizontal em viewports de `375px` a `1440px` e sem sobreposição de elementos.
- **SC-002**: 100% dos testes automatizados existentes e novos testes de estrutura/veracidade passam sem erros, bem como a verificação pós-build em `dist/` e `preview/`.
- **SC-003**: Contraste de textos e controles interativos mantém conformidade com WCAG 2.2 AA após os ajustes de camadas, gradientes e cards.

## Assumptions

- A referência `https://html.themiverse.com/shieldra-demo/index-2.html` orienta exclusivamente estrutura, composição, hierarquia visual, espaçamento e polimento de UI/UX, sem copiar código, imagens ou identidade visual proprietária do template.
- Todas as rotas internas (`/manifesto/`, `/laboratorios/`, `/projetos/`, `/diario/`, `/roadmap/`, etc.) herdam automaticamente as melhorias do Design System compartilhado.
