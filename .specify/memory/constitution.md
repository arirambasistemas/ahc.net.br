# Açaí Hacker Club (AHC) — Constituição Oficial

## Identificação do Projeto e Missão

- **Nome**: Açaí Hacker Club
- **Sigla**: AHC
- **Domínio**: https://acaihackerclub.com.br/
- **Origem**: Belém, Pará, Amazônia brasileira
- **Natureza**: Plataforma institucional, educacional e comunitária
- **Slogan**: Cultivando a curiosidade, construindo o futuro.
- **Assinatura**: Do Pará para o mundo.
- **Metodologia**: Specification-Driven Development (GitHub Spec Kit)
- **Identidade artística**: Amazonian Retrofuturism, Retro Computing e Pixel Art

O Açaí Hacker Club é uma iniciativa independente dedicada à cultura hacker, à eletrônica, à programação de microcontroladores, aos sistemas embarcados e ao compartilhamento de conhecimento na Amazônia. A plataforma DEVE contribuir para a formação de uma comunidade colaborativa, incentivar a experimentação tecnológica e documentar projetos educacionais relacionados ao hardware e ao software. Sua visão de longo prazo é permitir a construção de um laboratório coletivo, sustentável e mantido pela comunidade. As decisões técnicas DEVEM respeitar os valores institucionais, a autonomia tecnológica, a acessibilidade ao conhecimento e a sustentabilidade operacional.

## Princípios Fundamentais

### I. Propósito Comunitário e Independência (NON-NEGOTIABLE)

Toda funcionalidade DEVE contribuir direta ou indiretamente para a missão do Açaí Hacker Club. O desenvolvimento DEVE respeitar a independência institucional do AHC e priorizar:

- Formação de comunidade e projetos colaborativos.
- Experimentação tecnológica, eletrônica e sistemas embarcados.
- Educação, compartilhamento de conhecimento e autonomia tecnológica.
- Cultura hacker na Amazônia e periferia.
- Tecnologia acessível para crianças e adolescentes.

A plataforma NÃO DEVE ser descaracterizada como empresa comercial de segurança digital, marketplace, portal gamer ou plataforma genérica de serviços tecnológicos. A comunicação institucional DEVE representar a situação real da comunidade. É PROIBIDO apresentar como existentes: sede física não constituída, laboratórios indisponíveis, parceiros não confirmados, associados inexistentes, equipamentos não adquiridos, eventos não realizados, resultados não verificados ou métricas artificiais.

### II. Conhecimento Aberto e Colaboração (NON-NEGOTIABLE)

O conhecimento produzido pela comunidade DEVE ser organizado para favorecer o aprendizado, a reprodução de experimentos e a colaboração, incentivando hardware aberto, software livre, documentação técnica acessível, compartilhamento de código, projetos reproduzíveis, aprendizado coletivo, direito de reparar e reaproveitamento eletrônico.

Todo conteúdo técnico DEVE identificar sua autoria, referências e condições de utilização. As licenças aplicadas ao software, documentação e hardware DEVEM ser explícitas e compatíveis com suas dependências. Nenhum material de terceiros PODE ser redistribuído sem autorização ou licença apropriada. Informações pessoais, credenciais e configurações privadas NÃO DEVEM ser publicadas sob a justificativa de conhecimento aberto.

### III. Identidade Amazônica e Cultura Hacker Periférica (NON-NEGOTIABLE)

Toda experiência institucional DEVE preservar a identidade regional do Açaí Hacker Club com respeito e coerência, adotando o conceito artístico oficial **Amazonian Retrofuturism** e fundamentando a identidade visual em: cultura paraense, identidade amazônica, paisagens urbanas e ribeirinhas, arquitetura histórica de Belém, Retro Computing, Pixel Art de 8 e 16 bits, eletrônica experimental, cultura maker e hardware aberto.

A imagem de referência do emblema AHC DEVE orientar a construção da identidade visual, preservando quando aplicável: sigla AHC, moldura dourada pixelizada, azul-marinho, roxo açaí, pôr do sol amazônico e referências à cultura ribeirinha. A interface NÃO DEVE recorrer a clichês de criminalidade digital, personagens encapuzados, máscaras, estética militar ou excesso de efeitos Matrix.

### IV. Arquitetura Modular e Evolutiva (NON-NEGOTIABLE)

A plataforma DEVE possuir uma arquitetura modular, organizada e extensível, com separação clara de responsabilidades entre: apresentação, componentes, layouts, conteúdo, regras de negócio, integrações, configurações, infraestrutura e testes. O conteúdo institucional e educacional DEVE permanecer desacoplado da apresentação sempre que tecnicamente viável.

Componentes compartilhados DEVEM ser reutilizados, módulos NÃO DEVEM depender desnecessariamente de detalhes internos de outros módulos e integrações externas DEVEM utilizar interfaces e contratos explícitos. Decisões arquiteturais relevantes DEVEM ser registradas em Architecture Decision Records (ADRs).

A arquitetura DEVE permitir a evolução futura para catálogo de projetos, wiki, documentação técnica, diário de laboratório, trilhas educacionais, gestão de eventos, comunidade, portal de associados, gestão de equipamentos, inventário, transparência financeira e governança comunitária — sem autorizar a implementação prematura dessas funcionalidades.

### V. Simplicidade e Sustentabilidade Operacional (NON-NEGOTIABLE)

A solução mais simples capaz de atender aos requisitos DEVE ser priorizada, e toda dependência adicional DEVE possuir justificativa técnica. A plataforma DEVE minimizar custos operacionais, complexidade arquitetural, dependências externas, acoplamento entre serviços, consumo de recursos, esforço de manutenção e trabalho administrativo desnecessário.

Deve-se adotar geração estática, conteúdo estruturado e processamento no cliente quando adequados aos requisitos. Bancos de dados, filas, microsserviços, serviços distribuídos e infraestrutura adicional somente DEVEM ser introduzidos quando existir necessidade demonstrável. A arquitetura NÃO DEVE implementar funcionalidades especulativas, e toda complexidade adicional DEVE ser documentada e justificada.

### VI. Design System e Consistência da Experiência (NON-NEGOTIABLE)

Toda interface DEVE respeitar um Design System centralizado. A direção estrutural inicial DEVE considerar como referência `https://html.themiverse.com/shieldra-demo/index-2.html` para orientar qualidade visual, composição, hierarquia, espaçamento e organização dos componentes, sem autorizar a cópia de recursos proprietários.

O Design System DEVE contemplar: design tokens, paleta de cores, tipografia, escala de espaçamento, breakpoints, grid, bordas, superfícies, ícones, componentes, estados interativos, animações, formulários, estados de carregamento, estados vazios, estados de erro e elementos de documentação técnica.

Paleta institucional inicial:

- Azul-marinho: `#0D1626` | Azul secundário: `#111D30`
- Superfície: `#192237` | Superfície elevada: `#222D47`
- Dourado AHC: `#F7C85F` | Dourado escuro: `#C79435` | Dourado claro: `#FFDDA1`
- Roxo açaí: `#53367E` | Índigo: `#29345F` | Magenta: `#A13978`
- Laranja do pôr do sol: `#ED7753` | Verde açaizeiro: `#8EA65B`
- Texto principal: `#F4E8D5` | Texto secundário: `#B6A8C9` | Bordas: `#394568`

Tipografia preferencial: `Press Start 2P` (elementos especiais da marca), `Pixelify Sans` (chamadas institucionais), `IBM Plex Mono` (informações técnicas) e `Inter` (leitura contínua). Os elementos pixelizados NÃO DEVEM prejudicar a legibilidade. Mudanças na identidade visual DEVEM preservar a coerência com a marca e ser documentadas.

### VII. Qualidade Educacional e Reprodutibilidade (NON-NEGOTIABLE)

Toda publicação técnica DEVE priorizar precisão, clareza, aprendizado e possibilidade de reprodução nos domínios: eletrônica básica, eletrônica digital, MicroPython, ESP32, ESP8266, Arduino, sistemas embarcados, sensores e atuadores, robótica, IoT, protocolos de comunicação, prototipagem, reparo eletrônico e monitoramento ambiental.

Todo projeto educacional DEVE possuir, conforme aplicabilidade: identificação, objetivo, nível de dificuldade, pré-requisitos, conceitos estudados, lista de materiais, compatibilidade de hardware, versão do firmware, dependências, diagrama eletrônico, pinagem, instruções de montagem, código-fonte, procedimentos de teste, resultados esperados, resultados efetivamente obtidos, limitações, referências e possibilidades de evolução. Códigos, diagramas e instruções DEVEM ser revisados antes da publicação.

Todo experimento DEVE possuir estado explícito: `Proposta`, `Em desenvolvimento`, `Simulado`, `Validado em bancada`, `Publicado`, `Depreciado` ou `Arquivado`. Um projeto NÃO DEVE ser classificado como `Validado em bancada` sem evidência de teste físico; dados simulados DEVEM ser identificados como simulação; resultados esperados NÃO DEVEM ser confundidos com resultados observados.

### VIII. Segurança Eletrônica e Experimentação Responsável (NON-NEGOTIABLE)

Projetos de hardware DEVEM respeitar especificações elétricas e operacionais dos componentes, documentando: tensões de operação, limites de corrente, potência, polaridade, compatibilidade lógica, pinagem, alimentação, dissipação térmica, proteção dos componentes, segurança de baterias, riscos de curto-circuito e cuidados durante montagem e manutenção.

Instruções com microcontroladores DEVEM identificar o modelo específico da placa utilizada; a compatibilidade entre variantes de ESP32, Arduino e demais microcontroladores NÃO DEVE ser presumida. Projetos com rede elétrica, alta tensão, baterias de maior risco ou equipamentos potencialmente perigosos DEVEM receber tratamento específico de segurança e NÃO DEVEM ser apresentados como experimentos comuns para iniciantes. Projetos de comunicação sem fio DEVEM respeitar regulamentações aplicáveis, e experimentações DEVEM respeitar propriedade, consentimento, privacidade e legislação.

### IX. Security by Design e Privacy by Design (NON-NEGOTIABLE)

Segurança e privacidade DEVEM ser requisitos fundamentais de todas as funcionalidades, adotando conforme aplicabilidade: princípio do menor privilégio, validação de entradas, sanitização de conteúdo, proteção contra XSS, injeções, CSRF, SSRF e spam, rate limiting, CORS restritivo, Content Security Policy, HTTPS, headers de segurança, gerenciamento seguro de segredos, verificação de dependências vulneráveis, proteção de dados pessoais, controle de acesso e registro seguro de eventos.

Credenciais, tokens, senhas, chaves privadas e configurações sensíveis NÃO DEVEM ser versionados. Dados pessoais NÃO DEVEM ser expostos em logs, repositórios ou interfaces públicas. A coleta de dados DEVE ser limitada ao necessário, possuir finalidade legítima documentada e respeitar a LGPD. Simuladores educacionais NÃO DEVEM executar código arbitrário não confiável no servidor ou navegador sem isolamento adequado. Toda vulnerabilidade de impacto relevante DEVE ser avaliada antes da publicação, e riscos críticos não mitigados DEVEM bloquear a disponibilização da funcionalidade.

### X. Acessibilidade e Inclusão Digital (NON-NEGOTIABLE)

A plataforma DEVE adotar WCAG 2.2 nível AA como padrão e ser acessível a diferentes níveis de conhecimento, dispositivos, capacidades e condições de conectividade, garantindo: HTML semântico, navegação por teclado, indicadores de foco, contraste adequado, textos alternativos, hierarquia de títulos, formulários acessíveis, compatibilidade com leitores de tela, responsividade, mensagens de erro compreensíveis e respeito a `prefers-reduced-motion`.

Nenhuma informação essencial DEVE depender exclusivamente de cor, animação, áudio, efeito visual, movimento ou interação por mouse. A identidade pixel art NÃO DEVE comprometer a acessibilidade, e a experiência DEVE considerar pessoas iniciantes em eletrônica e programação.

### XI. Performance e Eficiência (NON-NEGOTIABLE)

A performance DEVE ser tratada como requisito arquitetural, otimizada para dispositivos móveis e conexões limitadas, priorizando: JavaScript mínimo, HTML eficiente, CSS organizado, imagens e fontes otimizadas, lazy loading quando apropriado, cache adequado, compressão, redução de requisições, estabilidade visual, carregamento progressivo e eliminação de dependências desnecessárias.

Metas de Core Web Vitals (percentil 75 de dados reais quando disponíveis): LCP até 2,5 s; CLS até 0,1; INP até 200 ms. Metas de Lighthouse em condições documentadas: Performance ≥ 90; Accessibility ≥ 95; Best Practices ≥ 95; SEO ≥ 95. Desvios DEVEM ser registrados com justificativa e métricas NÃO DEVEM ser declaradas sem medição.

### XII. SEO, AEO e GEO

A plataforma DEVE favorecer a descoberta por mecanismos de busca e sistemas de recuperação de conhecimento. Toda página pública relevante DEVE possuir URL semântica, title, meta description, canonical quando aplicável, Open Graph, hierarquia de títulos, conteúdo estruturado, links internos e metadados adequados, além de `sitemap.xml`, `robots.txt`, favicon e dados estruturados compatíveis com o conteúdo real.

Conteúdos técnicos DEVEM apresentar definições claras, autoria, referências, datas de atualização, especificações, exemplos, respostas objetivas e documentação verificável. Estratégias de SEO, AEO e GEO NÃO DEVEM comprometer a qualidade editorial; é PROIBIDO gerar avaliações fictícias, palavras-chave artificiais, endereços inexistentes, referências falsas ou conteúdo enganoso. A plataforma DEVE permitir integração com Google Search Console e análise de audiência com coleta mínima de dados.

### XIII. Qualidade de Engenharia e Test-First (NON-NEGOTIABLE)

Toda funcionalidade DEVE possuir critérios de aceite verificáveis e adotar abordagem Test-First (`Red → Green → Refactor`) para comportamentos novos ou modificados sempre que tecnicamente aplicável. Testes DEVEM ser proporcionais ao risco e complexidade (unitários, integração, contrato, end-to-end, componentes, acessibilidade, responsividade, segurança, performance, validação de links, validação de conteúdo e regressão).

Fluxos críticos DEVEM possuir cobertura automatizada, com referência mínima de 80% para código próprio com lógica de negócio, sem criar testes artificiais para inflar métricas. Todo defeito corrigido DEVE possuir teste de regressão quando aplicável. Código gerado por IA DEVE passar pelos mesmos critérios de revisão, segurança e qualidade do código manual. Testes não executados NÃO DEVEM ser reportados como aprovados.

### XIV. Observabilidade, Infraestrutura e Operação

A plataforma DEVE permitir acompanhamento de disponibilidade, erros e comportamento operacional, priorizando ambientes reproduzíveis (Docker, Docker Compose, health checks, logs estruturados, monitoramento, métricas, alertas, backups, recuperação e CI/CD quando aplicável). Serviços backend, quando introduzidos, DEVEM considerar OpenTelemetry, métricas compatíveis com Prometheus, correlação de logs e rastreamento de requisições.

A observabilidade DEVE respeitar a simplicidade operacional: uma plataforma estática NÃO DEVE receber infraestrutura complexa sem necessidade. Toda implantação DEVE possuir procedimento documentado de execução, atualização e recuperação, e segredos ou dados pessoais NÃO DEVEM ser registrados em monitoramento.

### XV. Specification-Driven Development (NON-NEGOTIABLE)

O GitHub Spec Kit DEVE ser utilizado como metodologia oficial. Toda funcionalidade relevante DEVE possuir especificação funcional, objetivos, histórias de usuário, requisitos funcionais e não funcionais, critérios de aceite, restrições, plano técnico, estratégia de testes e tarefas de implementação, seguindo o fluxo:

`Constitution → Specify → Clarify (se necessário) → Plan → Checklist (se aplicável) → Tasks → Analyze → Implement → Validate`

Os artefatos DEVEM permanecer consistentes entre si; a implementação NÃO DEVE introduzir funcionalidades fora do escopo aprovado; alterações relevantes de escopo DEVEM atualizar a especificação antes da implementação. Conflitos com princípios constitucionais DEVEM ser resolvidos antes do desenvolvimento, e princípios `NON-NEGOTIABLE` NÃO DEVEM ser ignorados por conveniência técnica. A documentação DEVE ser redigida em português brasileiro (identificadores de código podem usar inglês de forma consistente).

## Restrições Arquiteturais e Padrões de Desenvolvimento

### Stack Tecnológica

Como alternativa minimalista sem dependências externas (seguindo a arquitetura do `comoabrirmei.com.br`), pode-se adotar:

- Python 3 (gerador estático próprio).
- HTML5.
- CSS moderno.
- JavaScript vanilla.
- SVG.
- Geração estática.
- SEO estruturado (JSON-LD, Open Graph e sitemap).
- GitHub Pages e GitHub Actions.
- Cloudflare Web Analytics e Microsoft Clarity.

A adoção futura de backend, banco de dados ou serviços adicionais DEVE ser motivada por requisitos concretos e documentada em ADR.

### Conteúdo Estruturado

Sempre que adequado, manter conteúdos institucionais e educacionais em arquivos estruturados e versionáveis (Markdown, MDX, JSON, YAML, Content Collections ou equivalentes), separando conteúdo de apresentação e validando estruturas e metadados durante o build quando possível.

### Gestão de Dependências

Toda dependência DEVE possuir finalidade clara, licença compatível, avaliação de segurança, compatibilidade arquitetural e versão reproduzível via lockfiles quando aplicável. Dependências desnecessárias DEVEM ser removidas e atualizações incompatíveis avaliadas antes da adoção.

### Organização do Código e Documentação

O código DEVE apresentar nomes claros, responsabilidades bem definidas, tipagem adequada, tratamento explícito de erros, baixo acoplamento, alta coesão, componentes reutilizáveis, configurações centralizadas e ausência de duplicação desnecessária. Deve-se evitar hardcodes de configuração, componentes excessivamente grandes, abstrações prematuras, dependências circulares, código morto, segredos versionados, tratamento silencioso de erros e dados fictícios apresentados como reais.

Manter atualizados conforme necessidade: `README.md`, documentação de arquitetura, Design System, manual de identidade visual, manifesto, código de conduta, política de privacidade, roadmap, documentação de execução e deploy, ADRs, documentação de projetos, procedimentos operacionais e limitações conhecidas. A documentação DEVE evoluir junto com o código.

## Governança de Conteúdo, Comunitária, Escopo e Quality Gates

### Governança de Conteúdo

Todo conteúdo institucional DEVE ser coerente com a missão da comunidade e todo conteúdo técnico DEVE ter revisão proporcional ao risco e complexidade, distinguindo explicitamente: conteúdo institucional, proposta de projeto, experimento simulado, experimento físico, tutorial validado, pesquisa, opinião e visão de futuro. Referências e fontes DEVEM ser verificáveis. Imagens geradas por IA NÃO DEVEM ser apresentadas como fotografias reais de eventos, laboratórios ou equipamentos, e ilustrações conceituais DEVEM ser identificadas quando houver risco de interpretação equivocada.

### Governança Comunitária e Financeira

A plataforma DEVE preservar a possibilidade de evolução associativa, porém funcionalidades financeiras e administrativas somente PODEM ser disponibilizadas após definição dos requisitos jurídicos, contábeis, operacionais e de governança (natureza jurídica, responsabilidades, modelo de participação, regras de associação, gestão de recursos, prestação de contas, direitos e deveres, privacidade, segurança financeira, cancelamento e tomada de decisões). Recursos pessoais, empresariais e comunitários NÃO DEVEM ser misturados, nenhuma funcionalidade PODE induzir crença de associação formalizada sem confirmação, e toda arrecadação DEVE favorecer transparência financeira.

### Escopo Institucional Inicial

A primeira versão da plataforma DEVE ser orientada para: apresentação institucional, manifesto, princípios da cultura hacker, áreas de experimentação, catálogo educacional de projetos, documentação, diário de laboratório, cadastro de interessados, membros fundadores, roadmap, parcerias e simuladores educacionais. As áreas iniciais — **Eletrônica Lab**, **ESP Lab**, **MicroPython Lab**, **Arduino Lab**, **IoT Lab** e **ReHack Lab** — representam inicialmente trilhas de conhecimento e experimentação, não necessariamente laboratórios físicos disponíveis.

### Quality Gates

Toda entrega DEVE passar por avaliação constitucional (gates não aplicáveis DEVEM ser justificados; violações de princípios `NON-NEGOTIABLE` bloqueiam a aprovação):

1. **Gate 01 — Propósito**: A funcionalidade contribui para os objetivos do AHC?
2. **Gate 02 — Especificação**: Os requisitos e critérios de aceite estão documentados?
3. **Gate 03 — Arquitetura**: A solução respeita modularidade, simplicidade e sustentabilidade?
4. **Gate 04 — Design System**: A interface preserva a identidade institucional?
5. **Gate 05 — Segurança**: Os riscos relevantes foram identificados e tratados?
6. **Gate 06 — Privacidade**: A coleta e o tratamento de dados são necessários e adequados?
7. **Gate 07 — Acessibilidade**: Os requisitos aplicáveis de acessibilidade foram verificados?
8. **Gate 08 — Performance**: Os impactos de performance foram avaliados?
9. **Gate 09 — Qualidade Educacional**: Os conteúdos e experimentos são tecnicamente coerentes?
10. **Gate 10 — Segurança Eletrônica**: Os riscos físicos e elétricos dos experimentos foram considerados?
11. **Gate 11 — Testes**: Os critérios de aceite foram verificados?
12. **Gate 12 — Documentação**: A documentação foi criada ou atualizada?
13. **Gate 13 — Operação**: A funcionalidade pode ser mantida, implantada e diagnosticada?
14. **Gate 14 — Veracidade**: A implementação evita dados fictícios apresentados como reais?
15. **Gate 15 — Escopo**: A entrega respeita os requisitos aprovados?

### Definition of Ready

Uma funcionalidade estará pronta para desenvolvimento quando tiver: objetivo definido, usuários identificados, requisitos documentados, critérios de aceite verificáveis, dependências identificadas, riscos avaliados, arquitetura conforme a constituição, plano de testes definido e escopo delimitado.

### Definition of Done

Uma funcionalidade será concluída quando: requisitos aprovados atendidos, critérios de aceite verificados, testes aplicáveis executados e aprovados, código revisado, riscos de segurança tratados, acessibilidade e responsividade avaliadas, impactos de performance avaliados, documentação atualizada, limitações registradas, ausência de regressões críticas conhecidas e Quality Gates aplicáveis atendidos.

## Governança Constitucional

Esta constituição é a fonte normativa principal para as decisões de engenharia do Açaí Hacker Club. Toda especificação, plano, tarefa e implementação DEVE respeitar seus princípios. Em caso de interpretação conflitante, a priorização DEVE seguir a ordem: (1) Segurança, (2) Privacidade, (3) Veracidade, (4) Propósito comunitário, (5) Acessibilidade, (6) Qualidade educacional, (7) Sustentabilidade, (8) Qualidade de engenharia.

Alterações constitucionais DEVEM possuir justificativa, ser registradas, identificar princípios afetados, avaliar impactos arquiteturais e sobre especificações existentes, atualizar a versão semântica e a data da alteração, e ser aprovadas pelos responsáveis pela governança do projeto. Nenhum agente de inteligência artificial PODE alterar autonomamente princípios constitucionais para acomodar uma implementação.

Utiliza-se versionamento semântico: `MAJOR` (remoção ou redefinição incompatível de princípios e mudanças estruturais de governança), `MINOR` (novos princípios ou expansão material de requisitos) e `PATCH` (esclarecimentos, correções textuais e ajustes sem alteração de significado).

**Version**: 1.0.0 | **Ratified**: 2026-12-06 | **Last Amended**: 2026-12-06
