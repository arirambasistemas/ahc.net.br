# Açaí Hacker Club (`acaihackerclub.com.br`)

Site institucional, educacional e comunitário do **Açaí Hacker Club (AHC)** — *Cultivando a curiosidade, construindo o futuro. Do Pará para o mundo.*

Site estático gerado em **Python 3** (apenas biblioteca padrão, sem dependências externas).

## Como executar

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
python3 build.py
python3 build.py --preview
python3 tools/check.py dist
```

- `dist/`: versão de produção com links limpos (`/manifesto/`, `/projetos/`, etc.), `sitemap.xml`, `robots.txt`, `CNAME` e `.nojekyll`.
- `preview/`: versão com links relativos para abrir diretamente via `preview/index.html`.
- Deploy automatizado configurado em `.github/workflows/deploy.yml` para GitHub Pages.

## Pendências conhecidas (v1.0)

- **Medição Lighthouse / Web Vitals em produção**: executar auditoria real após a publicação no domínio `https://acaihackerclub.com.br/`.
