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

- `dist/`: saída de produção para GitHub Pages, com páginas, sitemap e resposta 404.
- `preview/`: saída com caminhos relativos para abrir em `preview/index.html` ou servir com `python3 -m http.server --directory preview 8000`.

O formulário de membros fundadores envia JSON para `/api/interesse`, configurado no atributo `data-endpoint` em `site_pages/participar.html`. A hospedagem precisa disponibilizar esse endpoint para receber inscrições.
