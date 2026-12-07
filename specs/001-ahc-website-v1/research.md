# Pesquisa Técnica e Decisões Arquiteturais: Açaí Hacker Club — Website v1.0

**Feature**: `001-ahc-website-v1` | **Data**: 2026-12-06

## 1. Escolha da Stack de Geração Estática

- **Decisão**: Adotar um gerador estático próprio em **Python 3** (apenas biblioteca padrão, sem dependências externas), gerando **HTML5**, **CSS moderno**, **JavaScript vanilla** e **SVG** para publicação estática em `dist/` (produção) e `preview/` (navegação local).
- **Justificativa**:
  - Alinha-se diretamente à seção *Stack Tecnológica* da Constituição (`v1.0.0`) e à arquitetura comprovada do projeto de referência `comoabrirmei.com.br`.
  - Elimina cadeia de dependências npm/node em produção, reduzindo superfície de vulnerabilidades, custo operacional e esforço de manutenção (Princípios IV, V e IX).
  - Garante controle total sobre HTML semântico, CSS com tokens do Design System, JavaScript mínimo (apenas onde há interatividade real), sprite SVG sob demanda, JSON-LD, Open Graph, `sitemap.xml` e `robots.txt`.
- **Alternativas consideradas**:
  - *Astro + TypeScript + MDX*: Excelente para sites baseados em conteúdo, porém introduz runtime Node.js e dezenas de pacotes npm para manter e auditar. Caso o volume editorial cresça além do gerenciável em Python + JSON/HTML estruturado no futuro, a migração poderá ser avaliada via ADR.

## 2. Estratégia de Conteúdo Desacoplado

- **Decisão**: Separar metadados estruturados (em arquivos JSON versionados em `data/`) e corpos de conteúdo (fragmentos HTML semânticos em `content/`) da camada de apresentação (templates/renderizadores em `generator/` e `parts/`).
- **Justificativa**:
  - Permite validar esquemas de projetos (até 30 itens: 10 iniciantes, 10 intermediários, 10 avançados), artigos do Diário de Laboratório e áreas de experimentação durante o build em Python antes de gerar qualquer página.
  - Mantém o conteúdo editável sem duplicar cabeçalho, rodapé, navegação ou marcações de SEO.
- **Alternativas consideradas**:
  - *Markdown puro com parser externo*: Exigiria biblioteca externa em Python (`markdown` / `mistune`), quebrando a meta de zero dependências externas. Fragmentos HTML5 limpos + JSON estruturado mantêm zero dependências e validação estrita no build.

## 3. Identidade Visual, Pixel Art e SVG

- **Decisão**:
  - Criar os elementos de marca (emblema AHC simplificado, logo horizontal, favicon, sprite de ícones) e ilustrações em **SVG** vetorial pixel-aligned e/ou **PNG** com `image-rendering: pixelated` aplicado exclusivamente à classe `.pixel-art`.
  - Injetar em cada página apenas os símbolos de `brand/icons/sprite.svg` efetivamente utilizados nela.
  - Carregar fontes preferenciais (`Press Start 2P`, `Pixelify Sans`, `IBM Plex Mono`, `Inter`) com `font-display: swap` e fallbacks de sistema adequados.
- **Justificativa**: Garante nitidez em telas HiDPI, peso reduzido de página, acessibilidade (`aria-hidden` em ícones decorativos, `alt` descritivo em ilustrações) e conformidade com os limites de LCP/CLS.
- **Pendência documentada**: Enquanto a imagem original do emblema AHC fornecida pelo mantenedor não estiver no repositório, utilizar um emblema SVG pixel-art fiel às especificações da Seção 4 (escudo pixelizado, sigla AHC dourada, paisagem de Belém, embarcação regional, pôr do sol e reflexos na água), pronto para substituição direta se necessário.

## 4. Simulador Interativo AHC Hardware Lab

- **Decisão**: Implementar o simulador 100% no cliente em JavaScript vanilla isolado (`parts/hardware-lab.js`), manipulando apenas estado local em memória (LED virtual, temperatura simulada, GPIO selecionado, telemetria em canvas/SVG leve, play/pause e cópia do código MicroPython para a área de transferência).
- **Justificativa**:
  - Atende integralmente aos requisitos de interatividade sem backend e sem execução de código arbitrário (Princípio IX e FR-003).
  - Respeita `prefers-reduced-motion` pausando automaticamente o piscar automático de LED quando o usuário prefere movimento reduzido.
  - Exibe aviso permanente de que se trata de simulação e que o pino GPIO deve ser adaptado ao hardware físico.

## 5. Formulário de Membros Fundadores e Integração Real

- **Decisão**: Implementar validação acessível no cliente e contrato explícito de envio `POST` JSON para endpoint configurável (`FOUNDERS_FORM_ENDPOINT` em configuração centralizada). Quando o endpoint estiver vazio/não configurado, exibir aviso transparente de que a integração de recebimento automático está pendente de infraestrutura, oferecendo canal de contato direto (`mailto:`) sem simular envio bem-sucedido.
- **Justificativa**: Cumpre estritamente o Princípio I (veracidade), Princípio IX (LGPD/segurança) e FR-010 ("não simular sucesso").

## 6. Testes, Qualidade e Deploy

- **Decisão**:
  - **Testes unitários e de contrato** com `unittest` (stdlib Python): validação de esquemas JSON, estados permitidos, ausência de placeholders, regras de veracidade e geração de rotas.
  - **Verificador estático pós-build** (`tools/check.py`): conferência de todos os links internos, âncoras, `title`, `meta description`, `canonical`, `alt` em imagens, presença de `sitemap.xml`/`robots.txt`/`404.html` e detecção de termos proibidos (ex.: promessas financeiras na v1).
  - **Deploy**: GitHub Actions (`.github/workflows/deploy.yml`) executando build, testes, `tools/check.py dist` e publicação no GitHub Pages com `CNAME` (`acaihackerclub.com.br`) e `.nojekyll`.
- **Alternativas consideradas**:
  - *Suite Playwright/Node separada*: Pode ser adicionada opcionalmente no futuro, mas manter o núcleo de testes em Python stdlib garante execução rápida e determinística em qualquer ambiente com Python 3.
