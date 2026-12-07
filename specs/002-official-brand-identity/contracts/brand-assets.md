# Contrato de Ativos da Marca e Metadados HTML

**Feature**: `002-official-brand-identity`

## 1. Metadados de Ícones no `<head>` (`generator/templates.py`)

Toda página HTML gerada deve referenciar:
- `<link rel="icon" type="image/svg+xml" href=".../favicon.svg">`
- `<link rel="icon" type="image/png" sizes="32x32" href=".../favicon-32.png">`
- `<link rel="icon" type="image/png" sizes="16x16" href=".../favicon-16.png">`
- `<link rel="alternate icon" href=".../favicon.ico">`
- `<link rel="apple-touch-icon" sizes="180x180" href=".../apple-touch-icon-180.png">`
- `<link rel="manifest" href=".../site.webmanifest">`
- `<meta property="og:image" content="https://acaihackerclub.com.br/assets/emblems/ahc-social-1024.png">`

## 2. Manifesto Web (`brand/favicon/site.webmanifest`)

Deve listar `icon-192.png` (`192x192`, `image/png`) e `icon-512.png` (`512x512`, `image/png`) com `theme_color` `#0D1626` e `background_color` `#0D1626`.

## 3. Remoção de Protótipos

- Arquivos prototipados `brand/emblems/ahc-icon.svg` e `brand/emblems/ahc-mono.svg` são substituídos pelos oficiais em `brand/emblems/` e `brand/monochrome/` e não devem ser referenciados por nenhuma página gerada.
