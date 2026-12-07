#!/usr/bin/env python3
"""Gera o site multipágina do Açaí Hacker Club a partir de site_pages/."""
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DOMAIN = "ahc.net.br"
SITE_URL = f"https://{DOMAIN}"
UPDATED_ISO = "2026-12-07"

PAGES = {
    "": ("home", "Açaí Hacker Club", "Comunidade independente em formação que leva eletrônica prática, MicroPython, ESP e Arduino a escolas públicas, espaços comunitários e periferias de Belém."),
    "manifesto": ("manifesto", "Manifesto", "Conheça os princípios do Açaí Hacker Club e nossa proposta de levar tecnologia para as comunidades de Belém."),
    "equipamentos": ("equipamentos", "Equipamentos e kits", "Uma proposta transparente de kits portáteis para aprender eletrônica, MicroPython, ESP e Arduino em comunidade."),
    "metodologia": ("metodologia", "Como aprendemos", "Um caminho prático e colaborativo: perguntar, investigar, prototipar, testar e compartilhar."),
    "projetos": ("projetos", "Projetos", "Ideias abertas de eletrônica, MicroPython, ESP e Arduino para aprender fazendo."),
    "cursos": ("cursos", "Cursos para instituições", "Cursos de programação com Python, MicroPython e ESP32 oferecidos a instituições estaduais e privadas."),
    "participar": ("participar", "Participe", "Jovens, educadores, voluntários, escolas e doadores de componentes podem construir o Açaí Hacker Club."),
    "sobre": ("sobre", "Sobre o projeto", "Uma comunidade independente em formação em Belém e Região Metropolitana, sem sede fixa."),
    "roadmap": ("roadmap", "Próximos passos", "Etapas propostas para formar a comunidade e levar atividades de tecnologia a novos espaços."),
    "conduta": ("conduta", "Convivência", "Combinados de acolhimento, ética hacker, segurança e respeito no Açaí Hacker Club."),
    "privacidade": ("privacidade", "Privacidade", "Entenda como o Açaí Hacker Club trata os dados enviados no formulário de interesse."),
}
NAV = (
    ("", "Início"),
    ("manifesto", "Manifesto"),
    ("equipamentos", "Kits"),
    ("cursos", "Cursos"),
    ("metodologia", "Como aprendemos"),
    ("projetos", "Projetos"),
    ("participar", "Participe"),
)
ROUTES = {
    "manifesto-completo": "manifesto",
    "manifesto": "manifesto",
    "principios": "metodologia",
    "laboratorios": "equipamentos",
    "projetos": "projetos",
    "participe": "participar",
    "parcerias": "participar",
    "faq": "participar",
    "roadmap": "roadmap",
    "sobre": "sobre",
    "codigo-de-conduta": "conduta",
    "politica-de-privacidade": "privacidade",
}
STATIC_FILES = (
    "index.css", "index.js", "favicon.ico", "favicon.svg",
    "apple-touch-icon-180.png", "icon-192.png", "icon-512.png",
    "site.webmanifest", "_headers",
)
STATIC_DIRS = ("fonts", "img")


def route_href(target: str, current: str, preview: bool) -> str:
    """Resolve uma rota estática nos modos de produção e preview local."""
    if not preview:
        return f"/{target}/" if target else "/"
    prefix = "../" if current else ""
    return f"{prefix}{target}/" if target else f"{prefix}index.html"


def rewrite_fragment_links(fragment: str, current: str, preview: bool) -> str:
    if preview:
        def replace_absolute(match: re.Match[str]) -> str:
            path = match.group(1).strip("/")
            suffix = match.group(2) or ""
            target = ROUTES.get(path, path)
            if target not in PAGES:
                return match.group(0)
            return f'href="{route_href(target, current, preview)}{suffix}"'

        fragment = re.sub(r'href="/([^"#]*)(#[^"]*)?"', replace_absolute, fragment)

    def replace(match: re.Match[str]) -> str:
        anchor = match.group(1)
        path, separator, suffix = anchor.partition("#")
        mapped_route = ROUTES.get(path) if path else ROUTES.get(suffix)
        if not mapped_route and path.startswith("lab-"):
            mapped_route = "projetos"
        target = mapped_route or (path if separator else None)
        if not target:
            return match.group(0)
        tail = f"#{suffix}" if separator else (f"#{path}" if mapped_route else "")
        return f'href="{route_href(target, current, preview)}{tail}"'

    return re.sub(r'href="#([^"]*)"', replace, fragment)


def promote_first_heading(fragment: str) -> str:
    """Use um H1 por documento quando o conteúdo veio da antiga página única."""
    if re.search(r"<h1\b", fragment, re.I):
        return fragment
    fragment = re.sub(r"<h2\b", "<h1", fragment, count=1, flags=re.I)
    return re.sub(r"</h2\s*>", "</h1>", fragment, count=1, flags=re.I)


def render_page(slug: str, preview: bool) -> str:
    source_name, title, description = PAGES[slug]
    fragment = (ROOT / "site_pages" / f"{source_name}.html").read_text(encoding="utf-8")
    if slug == "equipamentos":
        fragment = (ROOT / "site_pages/equipamentos.html").read_text(encoding="utf-8") + (ROOT / "site_pages/equipamentos-labs.html").read_text(encoding="utf-8")
    elif slug == "metodologia":
        fragment = (ROOT / "site_pages/metodologia-intro.html").read_text(encoding="utf-8") + (ROOT / "site_pages/metodologia.html").read_text(encoding="utf-8")
    if slug == "equipamentos":
        def link_to_lab_projects(match: re.Match[str]) -> str:
            tag = match.group(0)
            lab = re.search(r'data-lab-filter="([^"]+)"', tag)
            if lab:
                tag = tag.replace('href="#projetos"', f'href="#lab-{lab.group(1)}"')
            return tag

        fragment = re.sub(r'<a\b[^>]*>', link_to_lab_projects, fragment)
    fragment = promote_first_heading(fragment)
    fragment = rewrite_fragment_links(fragment, slug, preview)

    root = "../" if slug else ""
    nav_links = "".join(
        f'<a class="nav__link" href="{route_href(target, slug, preview)}"'
        f'{" aria-current=\"page\"" if target == slug else ""}>{label}</a>'
        for target, label in NAV
    )
    nav_links += f'<a class="nav__link" href="{route_href("", slug, preview)}#galeria">Galeria</a>'
    mobile_links = "".join(
        f'<a href="{route_href(target, slug, preview)}"'
        f'{" aria-current=\"page\"" if target == slug else ""}>{label}</a>'
        for target, label in NAV
    )
    mobile_links += f'<a href="{route_href("", slug, preview)}#galeria">Fotos e vídeos</a>'
    canonical_path = f"/{slug}/" if slug else "/"
    return f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title} | Açaí Hacker Club</title>
    <meta name="description" content="{description}">
    <link rel="canonical" href="{SITE_URL}{canonical_path}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta name="theme-color" content="#0b1026">
    <meta name="color-scheme" content="light">
    <meta property="og:site_name" content="Açaí Hacker Club">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{title} | Açaí Hacker Club">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{SITE_URL}{canonical_path}">
    <meta property="og:image" content="{SITE_URL}/img/identidade/ahc-logo-og.png">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" href="{root}favicon.ico" sizes="48x48">
    <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="{root}apple-touch-icon-180.png">
    <link rel="manifest" href="{root}site.webmanifest">
    <link rel="preload" href="{root}fonts/worksans-variable.ttf" as="font" type="font/ttf" crossorigin>
    <link rel="preload" href="{root}fonts/jetbrains-mono-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="{root}index.css">
  </head>
  <body id="top">
    <a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
    <div class="topbar"><div class="container topbar__in">
      <span class="topbar__item">Belém e Região Metropolitana · periferia amazônica</span>
      <span class="topbar__item status"><span class="status__dot" aria-hidden="true"></span>comunidade em formação</span>
    </div></div>
    <header class="header">
      <div class="container header__in">
        <a class="brand" href="{route_href('', slug, preview)}" aria-label="Açaí Hacker Club — página inicial"><img class="pixel" src="{root}img/identidade/ahc-emblema-principal.png" width="52" height="48" alt=""><span class="brand__name">Açaí <span>Hacker</span> Club</span></a>
        <nav class="nav" aria-label="Navegação principal">{nav_links}</nav>
        <a class="btn btn--primary btn--sm header__cta" href="{route_href('participar', slug, preview)}">Quero somar</a>
        <details class="mnav" data-mnav>
          <summary aria-label="Abrir menu de navegação"><svg class="icon-open" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg><svg class="icon-close" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"></path></svg></summary>
          <div class="mnav__panel">{mobile_links}<a class="btn btn--primary" href="{route_href('participar', slug, preview)}">Quero somar</a></div>
        </details>
      </div>
    </header>
    <main id="conteudo" tabindex="-1">{fragment}</main>
    <footer class="footer"><div class="container">
      <div class="footer__grid">
        <div><a class="brand" href="{route_href('', slug, preview)}"><img class="pixel" src="{root}img/identidade/ahc-emblema-principal.png" width="44" height="41" alt=""><span class="brand__name">Açaí <span>Hacker</span> Club</span></a><p class="footer__tag mt-4">Tecnologia feita junto, em Belém.</p><p>Comunidade em formação · sem sede fixa.</p></div>
        <nav aria-label="Explore o projeto"><h2>Conheça o AHC</h2><ul class="footer__links">{''.join(f'<li><a href="{route_href(target, slug, preview)}">{label}</a></li>' for target, label in NAV[1:])}<li><a href="{route_href("roadmap", slug, preview)}">Próximos passos</a></li></ul></nav>
        <nav aria-label="Transparência e convivência"><h2>Comunidade</h2><ul class="footer__links"><li><a href="{route_href("sobre", slug, preview)}">Sobre o projeto</a></li><li><a href="{route_href("conduta", slug, preview)}">Convivência</a></li><li><a href="{route_href("privacidade", slug, preview)}">Privacidade</a></li></ul></nav>
      </div>
      <div class="footer__bottom"><span>© 2026 Açaí Hacker Club. Iniciativa independente em formação.</span><span>Feito em Belém, no Pará.</span></div>
    </div></footer>
    <a class="to-top" href="#top" aria-label="Voltar ao topo" data-to-top><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"></path></svg></a>
    <script src="{root}index.js" defer></script>
  </body>
</html>
'''


def build_site(out_dir: pathlib.Path | None = None, preview: bool = False) -> pathlib.Path:
    target = out_dir or (ROOT / ("preview" if preview else "dist"))
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    for name in STATIC_FILES:
        shutil.copy2(ROOT / name, target / name)
    for name in STATIC_DIRS:
        shutil.copytree(ROOT / name, target / name)

    for slug in PAGES:
        page = render_page(slug, preview)
        if slug:
            page_dir = target / slug
            page_dir.mkdir(parents=True)
            (page_dir / "index.html").write_text(page, encoding="utf-8")
        else:
            (target / "index.html").write_text(page, encoding="utf-8")

    shutil.copy2(target / "index.html", target / "404.html")
    (target / "CNAME").write_text(f"{DOMAIN}\n", encoding="utf-8")
    (target / ".nojekyll").write_text("", encoding="utf-8")
    (target / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    urls = "\n".join(
        f"  <url><loc>{SITE_URL}{'/' + slug + '/' if slug else '/'}</loc><lastmod>{UPDATED_ISO}</lastmod></url>"
        for slug in PAGES
    )
    (target / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )
    return target


if __name__ == "__main__":
    is_preview = "--preview" in sys.argv
    out = build_site(preview=is_preview)
    print(f"Site gerado em: {out}")
