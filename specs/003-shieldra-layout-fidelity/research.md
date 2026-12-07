# Pesquisa de Refinamento Visual: Estilo Shieldra (index-2) com Identidade AHC

**Feature**: `003-shieldra-layout-fidelity` | **Data**: 2026-12-06

## 1. Mapeamento Visual Shieldra (`index-2`) → Açaí Hacker Club

- **Decisão**: Refinar `parts/style.css` e a marcação HTML em `generator/builders.py` e `generator/templates.py` para adotar o ritmo visual, proporções, espaçamentos, camadas de fundo, badges em pílula e hierarquia de cards do Shieldra `index-2`, usando 100% a paleta oficial do AHC, a fonte `Work Sans` e zero dependências externas.
- **Mapeamento por Bloco**:
  - **Hero**: Fundo em camadas (paisagem de Belém + grade tecnológica sutil em CSS puro + scrim escuro), eyebrow em pílula dourada, `h1` `800` com tracking ajustado, dual CTAs e cartão de destaque para o emblema AHC com moldura geométrica e glow roxo/dourado sutil.
  - **Hardware Lab**: Moldura estilo console/dashboard com barra de título técnica, grade de telemetria alinhada e terminal REPL.
  - **Manifesto (About Us)**: Grade em 2 colunas com imagem emoldurada, selo flutuante verídico (`Belém · PA — Comunidade em Formação`) e lista de pilares com marcadores visuais.
  - **Princípios (`01`–`10`)**: Substituir a grade de 5 colunas (que espremia os textos) por grade responsiva equilibrada (`repeat(auto-fit, minmax(220px, 1fr))`) com numeração em pílula e borda de acento.
  - **Áreas (`01`–`06`)**: Cards estilo *Services* numerados do Shieldra, com número `01`–`06` no topo, ilustração enquadrada, tags e rodapé de card com link `Explorar área →`.
  - **Modelo de Participação**: 3 colunas estilo *Pricing/Tiers* com destaque dourado no card central (`Associados`), sem preços nem promessas financeiras.
  - **FAQ e CTA Final**: Acordeão com indicador visual de abertura e banner final de alto impacto.
- **Justificativa**: Eleva o acabamento visual ao padrão da referência sem comprometer performance (CSS puro), acessibilidade (WCAG 2.2 AA) ou veracidade constitucional.
