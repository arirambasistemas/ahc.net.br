# Modelo de Dados e Inventário de Ativos: Identidade Visual Oficial

**Feature**: `002-official-brand-identity` | **Data**: 2026-12-06

## VarianteMarcaOficial

Define o mapeamento canônico dos ativos oficiais em `brand/` e seu destino em `dist/` / `preview/`:

| Variante | Origem no ZIP | Destino em `brand/` | Uso no Site | Tamanho Mínimo |
|---|---|---|---|---|
| Emblema Principal (SVG) | `01_emblema_principal/AHC_emblema_principal.svg` | `brand/emblems/ahc-emblem.svg` | Hero da Home | `>= 192px` largura |
| Emblema Principal (PNG transparente) | `01_emblema_principal/AHC_emblema_principal_transparente.png` | `brand/emblems/ahc-emblem.png` | Fallback / download institucional | `>= 192px` largura |
| Logo Horizontal (SVG) | `06_fundo_transparente/AHC_logo_horizontal.svg` | `brand/emblems/ahc-logo-horizontal.svg` | Cabeçalho (`<header>`) | Legível em mobile/desktop |
| Emblema Social / Simplificado (SVG) | `02_emblema_redes_sociais/AHC_emblema_social.svg` | `brand/emblems/ahc-social.svg` | Rodapé (`<footer>`) | `>= 64px` |
| Emblema Social 1024px (PNG) | `02_emblema_redes_sociais/AHC_emblema_social_1024px.png` | `brand/emblems/ahc-social-1024.png` | `og:image` (Open Graph) | `1024×1024` |
| Favicons & PWA | `04_favicon/*` | `brand/favicon/*` | `<head>` e `site.webmanifest` | `16px` a `512px` |
| Monocromática | `05_monocromatica/*` | `brand/monochrome/*` | Acervo oficial da marca | N/A |
| Produção (adesivo/camiseta/PCB) | `07_producao/*` | `brand/production/*` | Acervo oficial da marca | Conforme `README.md` |
| Prancha da Marca | `AHC_prancha_identidade_visual.png` | `brand/AHC_prancha_identidade_visual.png` | Referência visual oficial | N/A |
