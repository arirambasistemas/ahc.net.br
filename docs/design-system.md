# Design System — Açaí Hacker Club

Direção visual: **laboratório comunitário contemporâneo**. A interface combina superfícies claras e editoriais com o roxo açaí e um verde amazônico mais sóbrio. Pixel art aparece como elemento de identidade, enquanto títulos, navegação e leitura usam tipografia sem serifa.

## Cores da interface

- **Fundo**: `#F7F6F3`; alternância de seção: `#EFEDF2`.
- **Superfícies**: branco `#FFFFFF`; bordas `#E2DEE6`.
- **Texto**: `#211D26`; texto secundário `#5F5B65`.
- **Verde de ação e links**: `#47752C`; botão principal `#426F2D`.
- **Roxo açaí**: `#3E2156`; roxo complementar `#704694`.
- **Rodapé**: ameixa escuro `#2B2035`, com texto claro.

## Tipografia e componentes

- **Inter Variable** para títulos, navegação, botões e textos corridos.
- **JetBrains Mono Variable** para rótulos técnicos, identificadores, números e detalhes de interface.
- A escala de espaços usa múltiplos de 4 px; títulos e seções criam hierarquia antes de recorrer a cor ou decoração.
- Cards usam bordas leves e sombras curtas. Gradientes e animações ficam restritos a detalhes de marca.
- Estados, rótulos e avisos mantêm contraste legível; verde e roxo têm tons escuros adequados para texto em superfícies claras.
- A classe `.pixel` preserva a renderização pixelada apenas nos emblemas da marca.

Os tokens e componentes estão em `index.css`.
