# Açaí Hacker Club (`ahc.net.br`)

Site institucional estático do Açaí Hacker Club. Os conteúdos de cada página ficam em `site_pages/`; o gerador aplica navegação e estrutura comuns, e publica os arquivos em `dist/` ou `preview/`.

## Páginas

- `/`: apresentação resumida do projeto.
- `/manifesto/`: princípios e visão da comunidade.
- `/equipamentos/`: proposta de equipamentos e áreas de experimentação. Os itens são planos, não um inventário atual.
- `/metodologia/`: ciclo de aprendizagem e princípios de cultura hacker.
- `/projetos/`: propostas de projetos colaborativos.
- `/participar/`: formulário, parcerias e perguntas frequentes.
- `/sobre/`, `/roadmap/`, `/conduta/` e `/privacidade/`: informações complementares.

## Gerar o site

```bash
python3 build.py
python3 build.py --preview
python3 tools/check.py dist
```

- `dist/`: saída de produção para GitHub Pages, com páginas, sitemap, `robots.txt`, `llms.txt` e resposta 404 sem indexação.
- `preview/`: saída com caminhos relativos para abrir em `preview/index.html` ou servir com `python3 -m http.server --directory preview 8000`.

O formulário de membros fundadores envia JSON para `/api/interesse`, configurado no atributo `data-endpoint` em `site_pages/participar.html`. A hospedagem precisa disponibilizar esse endpoint para receber inscrições.

## SEO e descoberta

- Títulos, descrições, canonical, Open Graph, cartões do Twitter e JSON-LD são gerados em `build.py` a partir do mapa `PAGES`.
- `PAGE_LASTMOD` acompanha a data de alteração editorial de cada rota. Atualize apenas as páginas cujo conteúdo mudou de forma relevante.
- `sitemap.xml`, `robots.txt` e `llms.txt` são artefatos gerados em `dist/`; não edite a saída diretamente.
- `llms.txt` é um índice opcional para ferramentas que o leem, não uma exigência de indexação do Google.
- O deploy usa GitHub Pages. O arquivo `_headers` não é aplicado por essa hospedagem; suas regras são próprias de provedores como Cloudflare Pages e Netlify.
