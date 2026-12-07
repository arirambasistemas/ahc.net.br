# Contrato de Rotas Públicas e Estrutura de Páginas

**Feature**: `001-ahc-website-v1` | **Domínio**: `https://acaihackerclub.com.br/`

## 1. Rotas Públicas Obrigatórias

| Rota | Finalidade | SEO / Dados Estruturados |
|---|---|---|
| `/` | Landing page institucional completa (Barra superior, Header, Hero, Hardware Lab, Ecossistema, Manifesto resumo, Princípios, Áreas, Catálogo destaque, Tecnologia Amazônica, Roadmap, Visão do Laboratório, Participação, Diário destaque, Membros Fundadores, Parcerias, FAQ, CTA Final, Footer) | `Organization` (sem sede física/endereço fictício) + `WebSite` JSON-LD, Open Graph, Canonical |
| `/manifesto/` | Manifesto oficial integral do Açaí Hacker Club | `Article` JSON-LD, Open Graph, Canonical |
| `/laboratorios/` | Visão detalhada das 6 trilhas temáticas (`Eletrônica Lab`, `ESP Lab`, `MicroPython Lab`, `Arduino Lab`, `IoT Lab`, `ReHack Lab`) | `CollectionPage` JSON-LD |
| `/projetos/` | Catálogo completo de projetos com filtros por nível e tecnologia (suporte para até 30 projetos) | `CollectionPage` JSON-LD |
| `/projetos/<slug>/` | Documentação técnica em 15 seções padrão para cada projeto publicado | `TechArticle` JSON-LD |
| `/diario/` | Índice e filtro por categoria do Diário de Laboratório | `Blog` JSON-LD |
| `/diario/<slug>/` | Artigo individual do Diário de Laboratório | `BlogPosting` JSON-LD |
| `/roadmap/` | Linha de evolução em 4 fases (`Community Boot` a `AHC Headquarters`) | `WebPage` JSON-LD |
| `/sobre/` | Informações institucionais e estágio atual da comunidade | `AboutPage` JSON-LD |
| `/codigo-de-conduta/` | Código de conduta comunitário | `WebPage` JSON-LD |
| `/politica-de-privacidade/` | Política de privacidade e tratamento de dados (LGPD) | `WebPage` JSON-LD |
| `/contato/` | Canais de contato e orientações de participação/parcerias | `ContactPage` JSON-LD |
| `/404.html` | Página de erro 404 amigável com retorno à navegação | `noindex` |
| `/sitemap.xml` | Mapa de URLs públicas indexáveis | XML Sitemap padrão |
| `/robots.txt` | Diretivas de indexação apontando para `sitemap.xml` | Texto plano |

## 2. Contrato das 15 Seções de Documentação Técnica (`/projetos/<slug>/`)

Toda página de projeto deve conter âncoras navegáveis e índice lateral cobrindo:
1. Visão geral (`#visao-geral`)
2. Objetivo (`#objetivo`)
3. Conhecimentos necessários (`#conhecimentos`)
4. Lista de materiais (`#materiais`)
5. Links para aquisição (`#aquisicao`)
6. Diagrama eletrônico (`#diagrama`)
7. Pinagem (`#pinagem`)
8. Preparação do ambiente (`#ambiente`)
9. Instalação do firmware (`#firmware`)
10. Código-fonte (`#codigo`) — com syntax highlighting e botão copiar
11. Montagem (`#montagem`)
12. Testes (`#testes`)
13. Resultados (`#resultados`) — distinguindo esperado vs. observado
14. Problemas conhecidos (`#problemas`)
15. Melhorias futuras (`#melhorias`)

## 3. Contrato de Veracidade

- Dados estruturados (`JSON-LD`) NÃO DEVEM incluir `PostalAddress` físico, `Event` não confirmado, `AggregateRating` ou `memberCount` fictício.
- Imagens conceituais (ex.: *Visão do laboratório coletivo*) DEVEM exibir legenda/identificação explícita de representação conceitual.
