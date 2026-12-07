# Pesquisa Técnica: Adoção da Identidade Visual Oficial (AHC)

**Feature**: `002-official-brand-identity` | **Data**: 2026-12-06

## 1. Estratégia de Integração dos Ativos de `AHC_identidade_visual.zip`

- **Decisão**: Extrair e organizar todos os ativos oficiais do pacote `AHC_identidade_visual.zip` dentro de `brand/`, substituindo integralmente os arquivos prototipados (`ahc-emblem.svg`, `ahc-logo-horizontal.svg`, `ahc-icon.svg`, `ahc-mono.svg`, `favicon.svg`, `favicon.ico`, `site.webmanifest`).
- **Justificativa**:
  - Os arquivos SVG e PNG oficiais do pacote preservam a grade de pixels nativa (`192×176` para o emblema principal, `64×64` para o emblema social, e favicons desenhados à mão em `16×16` e `32×32`).
  - Usar `06_fundo_transparente/AHC_logo_horizontal.svg` no cabeçalho e `02_emblema_redes_sociais/AHC_emblema_social.svg` (64×64) no rodapé garante fundo transparente e integração limpa com o azul-marinho do tema.
  - Usar `02_emblema_redes_sociais/AHC_emblema_social_1024px.png` como `og:image` assegura compatibilidade universal com redes sociais e mensageiros (que nem sempre renderizam SVG em `og:image`).
- **Alternativas consideradas**:
  - *Converter tudo para PNG único*: Descartado, pois perderia a leveza e escalabilidade nítida dos SVGs oficiais no cabeçalho, Hero e favicon moderno.

## 2. Regras de Renderização e Tamanhos Mínimos

- **Decisão**:
  - Manter `.pixel-art { image-rendering: pixelated; }` nas imagens da marca.
  - Garantir no CSS e nos atributos `width`/`height`:
    - Emblema principal no Hero: mínimo `192px` de largura (ex.: `288×264` ou `192×176` / `384×352` conforme espaço disponível, respeitando proporção `192:176`).
    - Emblema social/simplificado no rodapé: `64×64` px (exatamente o tamanho nativo mínimo `64px`).
    - Logo horizontal no cabeçalho: proporção fiel ao SVG oficial (`height: 44px; width: auto`), legível em desktop e mobile.
- **Justificativa**: Cumpre estritamente o `README.md` do pacote oficial e evita borrões ou distorções.
