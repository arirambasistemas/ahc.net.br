# Especificação de Funcionalidade: Açaí Hacker Club — Website v1.0

**Feature Branch**: `001-ahc-website-v1`

**Created**: 2026-12-06

**Status**: Draft

**Input**: Descrição do usuário: "Açaí Hacker Club — Website v1.0: Amazonian Retro Computing & Open Hardware"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Conhecer o Açaí Hacker Club e sua Identidade Amazônica (Priority: P1)

Um visitante interessado em tecnologia, eletrônica ou cultura maker acessa a página inicial do Açaí Hacker Club (`https://acaihackerclub.com.br/`) para entender o que é a comunidade, sua origem em Belém (Pará), seu propósito educacional e seu estágio atual de formação.

**Why this priority**: É o ponto de entrada principal da plataforma; estabelece a identidade *Amazonian Retrofuturism*, comunica o manifesto com veracidade sobre a fase atual da comunidade e direciona o visitante para as demais jornadas.

**Independent Test**: Pode ser testada isoladamente acessando a página inicial e a página `/manifesto/`, verificando a exibição da barra de status, cabeçalho responsivo, seção Hero com paisagem ribeirinha de Belém em pixel art, manifesto, princípios da cultura hacker, visão do laboratório coletivo, FAQ e rodapé institucional.

**Acceptance Scenarios**:

1. **Given** um visitante acessando a página inicial em desktop ou dispositivo móvel, **When** a página carrega, **Then** ele visualiza a barra superior com localização (`BELÉM · PARÁ · AMAZÔNIA`), assinatura (`Do Pará para o mundo.`) e status real (`COMUNIDADE EM FORMAÇÃO`), o cabeçalho com navegação completa e CTA `Seja membro fundador`, e o Hero com o slogan `Cultivando a curiosidade. Construindo o futuro.` com legibilidade preservada.
2. **Given** um visitante navegando pelo conteúdo institucional, **When** ele lê o manifesto na página inicial ou na rota dedicada `/manifesto/`, os 10 princípios da cultura hacker, as áreas de experimentação, a visão do laboratório coletivo, o roadmap em 4 fases e o FAQ, **Then** todas as informações deixam explícito que a comunidade está em formação, sem apresentar sede física, associação formalizada, parceiros, equipamentos ou métricas como já existentes.
3. **Given** um visitante utilizando apenas teclado ou leitor de tela, **When** ele navega pelos menus, links, botões e seções, **Then** toda a navegação é operável por teclado, possui indicadores de foco visíveis, ordem lógica de leitura e textos alternativos nas ilustrações.

---

### User Story 2 - Explorar o Simulador Interativo de Hardware Lab (Priority: P1)

Um visitante curioso sobre programação embarcada interage com o painel demonstrativo **AHC Hardware Lab** logo após o Hero para visualizar como comandos em MicroPython controlam pinos GPIO, LEDs e leitura de temperatura em um microcontrolador ESP32-C6 simulado.

**Why this priority**: Traduz imediatamente a proposta prática da comunidade ("Do código ao mundo físico") sem exigir que o visitante já possua uma placa física, despertando interesse em eletrônica e sistemas embarcados.

**Independent Test**: Pode ser testada isoladamente na seção do Hardware Lab manipulando os controles de LED virtual, temperatura simulada, seleção de GPIO, pausa/retomada e cópia do código demonstrativo.

**Acceptance Scenarios**:

1. **Given** um visitante na seção **AHC Hardware Lab**, **When** ele altera o estado do LED virtual, ajusta a temperatura simulada ou seleciona outro pino GPIO demonstrativo, **Then** o painel atualiza visualmente o estado do componente, a telemetria simulada e o código exibido no terminal clássico.
2. **Given** um visitante visualizando o terminal de código, **When** ele aciona o botão de copiar código ou de iniciar/pausar a simulação, **Then** o código é copiado com feedback claro e a simulação alterna entre execução e pausa respeitando a preferência de movimento reduzido do dispositivo.
3. **Given** um visitante observando o simulador, **When** ele lê os avisos do painel, **Then** fica explicitamente indicado que se trata de uma simulação e que o GPIO deve ser adaptado à placa física e ao LED utilizados, sem permitir execução de código arbitrário enviado pelo usuário.

---

### User Story 3 - Manifestar Interesse como Membro Fundador ou Parceiro (Priority: P1)

Uma pessoa interessada em participar da comunidade ou uma instituição disposta a apoiar o projeto preenche o formulário de **Membros Fundadores** ou acessa a seção de **Parcerias** para registrar seu interesse.

**Why this priority**: A formação da comunidade depende diretamente da captação transparente de pessoas interessadas e potenciais apoiadores desde o lançamento.

**Independent Test**: Pode ser testada preenchendo e validando o formulário de cadastro de membros fundadores (campos obrigatórios, consentimento e envio real ou estado de pendência documentada) e verificando a seção de parcerias.

**Acceptance Scenarios**:

1. **Given** um visitante no formulário de Membros Fundadores, **When** ele preenche nome, e-mail, cidade, nível de conhecimento em eletrônica, áreas de interesse, tecnologias que deseja aprender, forma de contribuição, disponibilidade e marca o consentimento de comunicações, **Then** os dados são validados antes do envio e o texto deixa claro que se trata apenas de manifestação de interesse, sem vínculo associativo formal ou obrigação financeira.
2. **Given** que a infraestrutura real de recebimento de cadastros esteja configurada, **When** o visitante envia o formulário válido, **Then** o envio é processado com proteção contra spam/abuso e confirmação real ao usuário; caso não exista infraestrutura configurada no ambiente, o sistema exibe orientação transparente de pendência sem simular sucesso.

---

### User Story 4 - Navegar pelo Catálogo de Projetos, Documentação Técnica e Laboratórios (Priority: P2)

Um estudante ou entusiasta explora as 6 áreas temáticas de experimentação (Eletrônica Lab, ESP Lab, MicroPython Lab, Arduino Lab, IoT Lab e ReHack Lab), filtra o catálogo de projetos por nível ou tecnologia e acessa a documentação técnica completa de um projeto.

**Why this priority**: Entrega valor educacional contínuo e estruturado, permitindo que iniciantes e praticantes avancem "da curiosidade ao primeiro circuito" com documentação reproduzível e segura.

**Independent Test**: Pode ser testada filtrando projetos no catálogo (por nível e tecnologia) e abrindo uma página de documentação técnica para verificar suas 15 seções, avisos de segurança elétrica, tabelas de materiais/pinagem e cópia de código.

**Acceptance Scenarios**:

1. **Given** um visitante no catálogo de projetos (preparado para até 10 projetos iniciantes, 10 intermediários e 10 avançados), **When** ele aplica filtros por nível (`Todos`, `Iniciante`, `Intermediário`, `Avançado`) ou tecnologia (`MicroPython`, `Arduino`, `ESP32`, `IoT`, `Eletrônica`), **Then** apenas os projetos correspondentes são exibidos, mostrando nível, tecnologias, componentes, conceitos aprendidos e status real (identificando claramente projetos ainda não executados em bancada).
2. **Given** um visitante abrindo a documentação técnica de um projeto, **When** ele navega pelo índice lateral e pelas 15 seções padrão (visão geral, objetivo, conhecimentos necessários, lista de materiais, links de aquisição, diagrama, pinagem, preparação do ambiente, firmware, código-fonte, montagem, testes, resultados, problemas conhecidos e melhorias futuras), **Then** ele encontra avisos explícitos de segurança elétrica, compatibilidade de placa e botão para copiar código.

---

### User Story 5 - Ler o Diário de Laboratório e Conteúdos Institucionais (Priority: P3)

Um visitante explora o **Diário de Laboratório**, as possibilidades de **Tecnologia Amazônica**, o **Modelo de Participação Futura** e páginas institucionais de apoio (Sobre, Código de Conduta, Política de Privacidade, Contato e Roadmap).

**Why this priority**: Consolida a base editorial, a transparência institucional e o posicionamento regional sem bloquear o lançamento do núcleo principal.

**Independent Test**: Pode ser testada navegando pelas categorias do Diário de Laboratório, páginas institucionais e seção de modelo de participação futura.

**Acceptance Scenarios**:

1. **Given** um visitante no Diário de Laboratório, **When** ele filtra ou acessa artigos nas categorias definidas (Eletrônica, MicroPython, ESP32, Arduino, IoT, Cultura hacker, Reparo, Experimentos, Tecnologia amazônica), **Then** apenas publicações reais são exibidas, sem contadores fictícios de visualizações ou comentários.
2. **Given** um visitante consultando o Modelo de Participação Futura (`Comunidade`, `Associados`, `Mantenedores`), **When** ele lê os cards, **Then** não há preços, fluxos de pagamento ou promessa de benefícios indisponíveis, sendo informado que o modelo associativo será discutido coletivamente.

---

### Edge Cases

- O que acontece quando um usuário tenta enviar o formulário de Membros Fundadores com campos inválidos, e-mail malformado ou sem consentimento? O envio é bloqueado com mensagens claras e acessíveis junto aos campos afetados.
- O que acontece quando não há backend/serviço configurado para armazenar cadastros do formulário? O site não simula envio bem-sucedido; informa a limitação/pendência e oferece alternativa transparente de contato documentada.
- O que acontece quando um usuário ativa a preferência de movimento reduzido no sistema operacional? Animações decorativas (LEDs piscando, cursor, reflexos na água, nuvens, trilhas) são minimizadas ou desativadas automaticamente.
- O que acontece quando um filtro do catálogo de projetos ou do Diário de Laboratório não possui itens correspondentes (ex.: trilhas ainda sem projetos publicados)? Exibe estado vazio claro informando que ainda não há itens publicados naquele filtro, sem inventar projetos fictícios.
- O que acontece quando o usuário acessa uma URL inexistente? É exibida página de erro amigável com retorno à navegação principal.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: O site DEVE apresentar barra superior com localização (`BELÉM · PARÁ · AMAZÔNIA`), assinatura (`Do Pará para o mundo.`) e status real (`COMUNIDADE EM FORMAÇÃO`), além de cabeçalho responsivo com logo simplificada, links (`Início`, `Manifesto`, `Laboratórios`, `Projetos`, `Diário de laboratório`, `Roadmap`, `Participe`) e CTA `Seja membro fundador`.
- **FR-002**: A seção Hero DEVE apresentar paisagem ribeirinha de Belém em pixel art ao pôr do sol com camada escura de contraste, identificador `HARDWARE · CODE · COMMUNITY`, headline `Cultivando a curiosidade. Construindo o futuro.` (destacando `curiosidade`), descrição institucional, botões de ação (`Seja membro fundador` e `Conheça nosso manifesto`), assinatura e espaço reservado para o emblema AHC.
- **FR-003**: O site DEVE incluir a seção interativa **AHC Hardware Lab** representando um ESP32-C6 em pixel art conectado a sensores e LEDs virtuais, permitindo acender/apagar LED, alterar temperatura simulada, selecionar GPIO demonstrativo, visualizar telemetria simulada, iniciar/pausar a simulação e copiar o código MicroPython de exemplo, declarando explicitamente tratar-se de simulação e sem executar código arbitrário do usuário.
- **FR-004**: O site DEVE apresentar a faixa **Ecossistema Tecnológico** (`Ferramentas para construir o futuro.`) exibindo MicroPython, Python, ESP32, Arduino, Raspberry Pi, MQTT, KiCad, Linux, PlatformIO e GitHub com ícones autorizados e sem apresentá-los como patrocinadores.
- **FR-005**: O site DEVE apresentar a seção de **Manifesto** na página inicial e sua versão integral na rota dedicada `/manifesto/`, além dos 10 **Princípios da Cultura Hacker** em fichas numeradas (`01` a `10`) e da seção **Visão do Laboratório Coletivo** identificada explicitamente como representação conceitual futura.
- **FR-006**: O site DEVE apresentar as 6 **Áreas de Experimentação** (`01 — Eletrônica Lab`, `02 — ESP Lab`, `03 — MicroPython Lab`, `04 — Arduino Lab`, `05 — IoT Lab`, `06 — ReHack Lab`) claramente descritas como trilhas temáticas propostas (não instalações físicas existentes), com identificador, ilustração, descrição, tecnologias e link de exploração.
- **FR-007**: O site DEVE disponibilizar um **Catálogo de Projetos** com suporte estruturado para até 10 projetos iniciantes, 10 intermediários e 10 avançados, filtros por nível e tecnologia (`Todos`, `Iniciante`, `Intermediário`, `Avançado`, `MicroPython`, `Arduino`, `ESP32`, `IoT`, `Eletrônica`), e **Documentação Técnica** estruturada em 15 seções padrão com índice lateral, tabelas de materiais/pinagem, avisos de segurança elétrica, compatibilidade de placa e botão de cópia de código.
- **FR-008**: O site DEVE apresentar as seções **Tecnologia Amazônica** (como possibilidades de pesquisa e experimentação), **Roadmap da Comunidade** em 4 fases (`Community Boot`, `Portable Lab`, `Collective Hardware`, `AHC Headquarters`) sem datas ou metas financeiras fictícias, e **Modelo de Participação** (`Comunidade`, `Associados`, `Mantenedores`) sem preços, pagamentos ou promessa de benefícios indisponíveis.
- **FR-009**: O site DEVE incluir o **Diário de Laboratório** com suporte às 9 categorias temáticas e apenas conteúdos reais (sem métricas ou comentários fictícios), seção de **Parcerias** (sem parceiros não confirmados), **FAQ** com as 11 perguntas essenciais refletindo a fase atual, **CTA final** noturno amazônico e **Footer** organizado em 4 colunas (`Comunidade`, `Laboratórios`, `Conhecimento`, `Participação`).
- **FR-010**: O site DEVE disponibilizar formulário de cadastro de **Membros Fundadores** com os campos obrigatórios/previstos (nome, e-mail, cidade, nível de conhecimento em eletrônica, áreas de interesse, tecnologias que deseja aprender, como gostaria de contribuir, disponibilidade para encontros e consentimento explícito para comunicações), validação de dados, proteção contra spam/abuso, aviso de que não gera vínculo associativo ou obrigação financeira e integração real (ou documentação transparente de pendência sem simular sucesso).
- **FR-011**: O site DEVE garantir acessibilidade conforme WCAG 2.2 nível AA (navegação por teclado, foco visível, contraste adequado, textos alternativos, sem dependência exclusiva de cor ou movimento, respeito a `prefers-reduced-motion`) e identidade visual *Amazonian Retrofuturism* baseada no emblema AHC e na paleta institucional definida.
- **FR-012**: O site DEVE disponibilizar páginas institucionais de apoio (`Sobre`, `Código de Conduta`, `Política de Privacidade`, `Contato`, `Roadmap`), metadados completos de SEO/AEO/GEO (`title`, `meta description`, `canonical`, `Open Graph`, `sitemap.xml`, `robots.txt`, favicon, dados estruturados verídicos) e NÃO DEVE incluir funcionalidades fora de escopo (mensalidades, checkout, pagamentos, portal autenticado, gestão associativa, tesouraria, controle de acesso físico, reserva de equipamentos, marketplace, fórum próprio ou app mobile).

### Key Entities

- **Projeto Educacional**: Representa um experimento ou guia técnico no catálogo; contém título, capa, descrição, nível (`Iniciante`, `Intermediário`, `Avançado`), tecnologias, componentes, conceitos aprendidos, tempo estimado (quando disponível), estado (`Proposta`, `Em desenvolvimento`, `Simulado`, `Validado em bancada`, `Publicado`, `Depreciado`, `Arquivado`), documentação nas 15 seções e repositório (quando disponível).
- **Artigo do Diário de Laboratório**: Publicação editorial da comunidade; contém título, capa (pixel art ou foto real), categoria (entre as 9 definidas), autoria, data de atualização, referências e conteúdo.
- **Trilha / Área de Experimentação**: Representa uma das 6 áreas temáticas (`Eletrônica Lab` a `ReHack Lab`); contém identificador numérico, título, ilustração, descrição, tecnologias associadas e destino de navegação.
- **Manifestação de Interesse (Membro Fundador)**: Registro enviado por interessado; contém nome, e-mail, cidade, nível em eletrônica, áreas de interesse, tecnologias desejadas, forma de contribuição, disponibilidade e consentimento LGPD.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% das seções previstas para a página inicial e rotas institucionais essenciais (`/manifesto/`, áreas, catálogo, documentação modelo, diário, roadmap, FAQ, código de conduta e política de privacidade) estão acessíveis sem links quebrados em desktop e dispositivos móveis.
- **SC-002**: Visitantes conseguem completar a simulação no **AHC Hardware Lab** (alternar LED, ajustar temperatura, trocar GPIO, pausar/retomar e copiar código) e localizar qualquer área ou projeto filtrado em menos de 30 segundos.
- **SC-003**: O site atinge metas de eficiência e qualidade em medições reais documentadas: LCP inferior a 2,5 segundos, CLS inferior a 0,1, INP de até 200 milissegundos e pontuação superior a 95 em Acessibilidade, Boas Práticas e SEO (e mínimo 90 em Performance).
- **SC-004**: 100% do conteúdo publicado respeita a regra de veracidade institucional (zero sedes físicas, associados, parceiros, repositórios, custos, datas ou métricas fictícias apresentadas como reais).

## Assumptions

- **Ativos visuais de referência**: A imagem original do emblema AHC em pixel art e o catálogo de projetos ESP32-C6 mencionados como referências serão fornecidos pelo responsável do projeto ou gerados/adaptados conforme as diretrizes da marca antes da implementação final dos ativos.
- **Integração do formulário de Membros Fundadores**: Como ainda não há serviço de backend definido no repositório, o planejamento técnico (`/speckit-plan`) definirá o provedor/endpoint real de recebimento ou registrará formalmente a pendência sem simular sucesso no envio.
- **Domínio e repositório**: O domínio de produção é `https://acaihackerclub.com.br/`; o nome do diretório local (`ahc.net.br`) será tratado no planejamento de deploy conforme decisão do mantenedor.
- **Conteúdo inicial real**: Artigos do Diário de Laboratório e projetos do catálogo serão publicados apenas com conteúdos reais validados, mantendo estrutura pronta para expansão até 30 projetos (10 por nível).
