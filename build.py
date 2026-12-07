#!/usr/bin/env python3
"""Gera o site multipágina do Açaí Hacker Club a partir de site_pages/."""
import html
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DOMAIN = "ahc.net.br"
SITE_URL = f"https://{DOMAIN}"
SITE_NAME = "Açaí Hacker Club"

PAGES = {
    "": ("home", "Comunidade hacker e maker em Belém", "Comunidade independente em formação que leva eletrônica prática, MicroPython, ESP e Arduino a escolas públicas, espaços comunitários e periferias de Belém."),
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
# Atualize somente a rota cujo conteúdo mudou de forma relevante.
PAGE_LASTMOD = {
    "": "2026-12-07",
    "manifesto": "2026-12-07",
    "equipamentos": "2026-12-07",
    "metodologia": "2026-12-07",
    "projetos": "2026-12-07",
    "cursos": "2026-12-07",
    "participar": "2026-12-07",
    "sobre": "2026-12-07",
    "roadmap": "2026-12-07",
    "conduta": "2026-12-07",
    "privacidade": "2026-12-07",
}
LLMS_PAGES = ("", "manifesto", "equipamentos", "metodologia", "projetos", "cursos", "participar", "sobre", "roadmap")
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
    "site.webmanifest",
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


def page_title(title: str) -> str:
    """Usa título descritivo e acrescenta a marca uma única vez."""
    return f"{title} | {SITE_NAME}"


def canonical_url(slug: str) -> str:
    return f"{SITE_URL}{'/' + slug + '/' if slug else '/'}"


def build_json_ld(slug: str, title: str, description: str, canonical: str) -> str:
    """Publica entidades e relação de navegação usando apenas dados verificáveis."""
    organization_id = f"{SITE_URL}/#organization"
    website_id = f"{SITE_URL}/#website"
    organization = {
        "@type": "Organization",
        "@id": organization_id,
        "name": SITE_NAME,
        "alternateName": "AHC",
        "url": f"{SITE_URL}/",
        "description": "Comunidade independente dedicada à cultura hacker, eletrônica, sistemas embarcados e hardware aberto em Belém, Pará.",
        "email": "contato@ahc.net.br",
        "areaServed": {"@type": "AdministrativeArea", "name": "Belém e Região Metropolitana, Pará, Brasil"},
        "logo": {
            "@type": "ImageObject",
            "url": f"{SITE_URL}/img/identidade/ahc-emblema-principal.png",
            "width": 1152,
            "height": 1056,
        },
    }
    graph = [
        organization,
        {
            "@type": "WebSite",
            "@id": website_id,
            "url": f"{SITE_URL}/",
            "name": SITE_NAME,
            "description": PAGES[""][2],
            "inLanguage": "pt-BR",
            "publisher": {"@id": organization_id},
        },
    ]
    page_type = {"sobre": "AboutPage", "contato": "ContactPage", "projetos": "CollectionPage"}.get(slug, "WebPage")
    graph.append({
        "@type": page_type,
        "@id": f"{canonical}#webpage",
        "url": canonical,
        "name": title,
        "description": description,
        "inLanguage": "pt-BR",
        "dateModified": PAGE_LASTMOD[slug],
        "isPartOf": {"@id": website_id},
        "about": {"@id": organization_id},
    })
    if slug:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": title, "item": canonical},
            ],
        })
    payload = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    safe_payload = payload.replace("<", "\\u003c")
    return f'<script type="application/ld+json">{safe_payload}</script>'


def build_llms_txt() -> str:
    lines = [
        f"# {SITE_NAME}",
        "",
        "> Comunidade independente em formação, dedicada à cultura hacker, eletrônica prática, MicroPython, ESP, Arduino e hardware aberto em Belém e Região Metropolitana, Pará.",
        "> Não possui sede fixa; kits, laboratórios e atividades descritos como propostas são planos, não instalações ou inventários atuais.",
        "",
        "## Páginas principais",
        "",
    ]
    for slug in LLMS_PAGES:
        _, title, description = PAGES[slug]
        url = canonical_url(slug)
        lines.append(f"- [{title}]({url}): {description}")
    lines.extend([
        "",
        "## Informações institucionais",
        "",
        f"- [Código de convivência]({canonical_url('conduta')}): combinados de acolhimento, ética hacker, segurança e respeito.",
        f"- [Privacidade]({canonical_url('privacidade')}): tratamento de dados enviados pelo formulário de interesse.",
        f"- [Contato e participação]({canonical_url('participar')}): formulário e canais para participação, oficinas e apoio.",
        "",
    ])
    return "\n".join(lines)


def render_404(preview: bool) -> str:
    """Gera uma página 404 de verdade, fora do índice e do sitemap."""
    page = render_page("", preview)
    page = re.sub(r"<title>.*?</title>", "<title>Página não encontrada | Açaí Hacker Club</title>", page, count=1)
    page = re.sub(
        r'<meta name="description" content="[^"]*">',
        '<meta name="description" content="O endereço solicitado não foi encontrado no Açaí Hacker Club.">',
        page,
        count=1,
    )
    page = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,follow">', page, count=1)
    page = re.sub(r'^\s*<link rel="canonical"[^>]*>\s*$', "", page, count=1, flags=re.M)
    page = re.sub(r'^\s*<meta property="og:url"[^>]*>\s*$', "", page, count=1, flags=re.M)
    page = re.sub(r'^\s*<script type="application/ld\+json">.*?</script>\s*$', "", page, count=1, flags=re.M | re.S)
    page = re.sub(r'^\s*<meta (?:property="og:|name="twitter:)[^>]*>\s*$', "", page, flags=re.M)
    body = (
        '<section class="section"><div class="container">'
        '<p class="eyebrow">ERRO 404</p>'
        '<h1>Esta página não foi encontrada.</h1>'
        '<p class="lead">O endereço pode ter mudado ou não existe. Volte ao início para continuar explorando o AHC.</p>'
        f'<p><a class="btn btn--primary" href="{route_href("", "", preview)}">Voltar para o início</a></p>'
        '</div></section>'
    )
    return re.sub(r'(<main id="conteudo" tabindex="-1">).*?(</main>)', rf"\g<1>{body}\g<2>", page, count=1, flags=re.S)


def render_page(slug: str, preview: bool) -> str:
    source_name, title, description = PAGES[slug]
    full_title = page_title(title)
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
    canonical = canonical_url(slug)
    safe_title = html.escape(full_title, quote=True)
    safe_description = html.escape(description, quote=True)
    social_image = f"{SITE_URL}/img/og-ahc.png"
    social_alt = "Emblema e logotipo do Açaí Hacker Club, com a assinatura Cultivando a curiosidade. Construindo o futuro. Belém, Pará."
    json_ld = build_json_ld(slug, full_title, description, canonical)
    return f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{safe_title}</title>
    <meta name="description" content="{safe_description}">
    <link rel="canonical" href="{canonical}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta name="theme-color" content="#0b1026">
    <meta name="color-scheme" content="light">
    <meta property="og:site_name" content="{SITE_NAME}">
    <meta property="og:locale" content="pt_BR">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{safe_title}">
    <meta property="og:description" content="{safe_description}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{social_image}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{social_alt}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{safe_title}">
    <meta name="twitter:description" content="{safe_description}">
    <meta name="twitter:image" content="{social_image}">
    <meta name="twitter:image:alt" content="{social_alt}">
    {json_ld}
    <link rel="icon" href="{root}favicon.ico" sizes="48x48">
    <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="{root}apple-touch-icon-180.png">
    <link rel="manifest" href="{root}site.webmanifest">
    <!-- Work Sans usa font-display: swap; não pré-carregamos o TTF grande para priorizar conteúdo e imagem principal. -->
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
        ignore = shutil.ignore_patterns("inter-latin-wght-normal.woff2") if name == "fonts" else None
        shutil.copytree(ROOT / name, target / name, ignore=ignore)

    for slug in PAGES:
        page = render_page(slug, preview)
        if slug:
            page_dir = target / slug
            page_dir.mkdir(parents=True)
            (page_dir / "index.html").write_text(page, encoding="utf-8")
        else:
            (target / "index.html").write_text(page, encoding="utf-8")

    (target / "404.html").write_text(render_404(preview), encoding="utf-8")
    (target / "CNAME").write_text(f"{DOMAIN}\n", encoding="utf-8")
    (target / ".nojekyll").write_text("", encoding="utf-8")
    (target / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    urls = "\n".join(
        f"  <url><loc>{canonical_url(slug)}</loc><lastmod>{PAGE_LASTMOD[slug]}</lastmod></url>"
        for slug in PAGES
    )
    (target / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )
    (target / "llms.txt").write_text(build_llms_txt(), encoding="utf-8")
    return target


if __name__ == "__main__":
    is_preview = "--preview" in sys.argv
    out = build_site(preview=is_preview)
    print(f"Site gerado em: {out}")
