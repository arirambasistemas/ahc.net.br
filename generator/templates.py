"""Templates HTML5, barra superior, cabeçalho, rodapé, SEO/JSON-LD e sprite SVG."""
import html as _html
import json
import re
from xml.etree import ElementTree as ET

from generator.config import (
    CF_BEACON_TOKEN,
    FOOTER_COLUMNS,
    NAV_ITEMS,
    ORIGIN,
    ROOT,
    SITE_NAME,
    SITE_URL,
    SLOGAN,
    STATUS_TEXT,
    UPDATED_ISO,
)

esc = _html.escape
USE_ICON_RE = re.compile(r'<use\s+href="#([a-z0-9-]+)"')


def route_href(slug: str, depth: int = 0, preview: bool = False, anchor: str = "") -> str:
    """Resolve URL interna para produção (/slug/) ou preview (relativo index.html)."""
    prefix = "../" * depth if preview and depth > 0 else ("./" if preview else "/")
    if slug == "home":
        base = f"{prefix}index.html" if preview else "/"
    else:
        base = f"{prefix}{slug}/index.html" if preview else f"/{slug}/"
    return f"{base}{anchor}"


def asset_href(rel_path: str, depth: int = 0, preview: bool = False) -> str:
    """Resolve caminho de ativo estático."""
    clean = rel_path.lstrip("/")
    if preview:
        prefix = "../" * depth if depth > 0 else ""
        return f"{prefix}{clean}"
    return f"/{clean}"


def extract_used_sprite(html_body: str) -> str:
    """Embute apenas os símbolos de brand/icons/sprite.svg usados na página."""
    sprite_path = ROOT / "brand" / "icons" / "sprite.svg"
    if not sprite_path.exists():
        return ""
    used = set(USE_ICON_RE.findall(html_body))
    if not used:
        return ""
    tree = ET.fromstring(sprite_path.read_text(encoding="utf-8"))
    ns = {"svg": "http://www.w3.org/2000/svg"}
    symbols = []
    for sym in tree.findall(".//svg:symbol", ns) + tree.findall(".//symbol"):
        sym_id = sym.attrib.get("id")
        if sym_id in used:
            ET.register_namespace("", "http://www.w3.org/2000/svg")
            symbols.append(ET.tostring(sym, encoding="unicode"))
    if not symbols:
        return ""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" '
        'style="position:absolute;width:0;height:0;overflow:hidden">'
        f"{''.join(symbols)}</svg>"
    )


def build_json_ld(page_type: str, title: str, description: str, canonical: str, extra: dict | None = None) -> str:
    """Gera JSON-LD verídico (sem endereço físico, eventos ou métricas fictícias)."""
    graph = [
        {
            "@type": "Organization",
            "name": SITE_NAME,
            "alternateName": "AHC",
            "url": SITE_URL,
            "description": "Comunidade independente dedicada à cultura hacker, eletrônica, sistemas embarcados e hardware aberto na Amazônia.",
        },
        {
            "@type": page_type,
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "pt-BR",
            "dateModified": UPDATED_ISO,
        },
    ]
    if extra:
        graph.append(extra)
    payload = {"@context": "https://schema.org", "@graph": graph}
    return f'<script type="application/ld+json">{json.dumps(payload, ensure_ascii=False)}</script>'


def render_topbar() -> str:
    return (
        '<div class="topbar" role="region" aria-label="Localização e status da comunidade">'
        '<div class="container topbar-inner">'
        '<span class="topbar-loc"><span class="status-dot" aria-hidden="true"></span>'
        'BELÉM · PARÁ · AMAZÔNIA <span class="sep" aria-hidden="true">|</span> '
        '<span class="topbar-sig">Do Pará para o mundo.</span></span>'
        f'<span class="topbar-status">STATUS: <strong>{esc(STATUS_TEXT)}</strong></span>'
        '</div></div>'
    )


def render_header(current_slug: str, depth: int, preview: bool) -> str:
    home_url = route_href("home", depth, preview)
    logo_url = asset_href("assets/emblems/ahc-logo-horizontal.svg", depth, preview)
    cta_url = route_href("contato", depth, preview)
    nav_links = []
    for item in NAV_ITEMS:
        href = route_href(item["slug"], depth, preview, item["anchor"])
        is_current = item["slug"] == current_slug and not item["anchor"]
        aria = ' aria-current="page"' if is_current else ""
        nav_links.append(f'<a href="{esc(href)}"{aria}>{esc(item["label"])}</a>')
    return (
        '<header class="site-header">'
        '<div class="container header-inner">'
        f'<a class="brand-link" href="{esc(home_url)}" aria-label="Açaí Hacker Club — Página inicial">'
        f'<img src="{esc(logo_url)}" alt="Açaí Hacker Club" width="220" height="44" class="pixel-art">'
        '</a>'
        '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">'
        '<span class="sr-only">Abrir menu de navegação</span>'
        '<span aria-hidden="true">MENU</span>'
        '</button>'
        '<nav id="site-nav" class="site-nav" aria-label="Navegação principal">'
        f'{"".join(nav_links)}'
        f'<a class="btn btn-primary btn-sm" href="{esc(cta_url)}">Participe</a>'
        '</nav></div></header>'
    )


def render_footer(depth: int, preview: bool) -> str:
    emblem_url = asset_href("assets/emblems/ahc-social.svg", depth, preview)
    cols_html = []
    for col in FOOTER_COLUMNS:
        links = []
        for lk in col["links"]:
            href = route_href(lk["slug"], depth, preview, lk["anchor"])
            links.append(f'<li><a href="{esc(href)}">{esc(lk["label"])}</a></li>')
        cols_html.append(
            '<div class="footer-col">'
            f'<h3>{esc(col["title"])}</h3>'
            f'<ul>{"".join(links)}</ul>'
            '</div>'
        )
    return (
        '<footer class="site-footer">'
        '<div class="container footer-grid">'
        '<div class="footer-brand">'
        f'<img src="{esc(emblem_url)}" alt="Emblema oficial Açaí Hacker Club" width="64" height="64" class="pixel-art">'
        f'<p class="footer-slogan"><strong>{esc(SITE_NAME)}</strong> — {esc(SLOGAN)}</p>'
        f'<p class="footer-origin">{esc(ORIGIN)}</p>'
        '</div>'
        f'{"".join(cols_html)}'
        '</div>'
        '<div class="container footer-bottom">'
        f'<p>Açaí Hacker Club — Comunidade em formação. Conteúdo sob licença aberta indicada em cada publicação.</p>'
        '</div></footer>'
    )


def render_page(
    *,
    title: str,
    description: str,
    body_html: str,
    current_slug: str,
    canonical_path: str,
    depth: int = 0,
    preview: bool = False,
    page_type: str = "WebPage",
    extra_json_ld: dict | None = None,
    noindex: bool = False,
    extra_scripts: list[str] | None = None,
) -> str:
    full_title = f"{title} | {SITE_NAME}" if current_slug != "home" else title
    canonical = f"{SITE_URL}{canonical_path}"
    style_url = asset_href("assets/style.css", depth, preview)
    app_js_url = asset_href("assets/app.js", depth, preview)
    favicon_svg = asset_href("favicon.svg", depth, preview)
    favicon_32 = asset_href("favicon-32.png", depth, preview)
    favicon_16 = asset_href("favicon-16.png", depth, preview)
    favicon_ico = asset_href("favicon.ico", depth, preview)
    apple_icon = asset_href("apple-touch-icon-180.png", depth, preview)
    manifest_url = asset_href("site.webmanifest", depth, preview)
    og_image = f"{SITE_URL}/assets/emblems/ahc-social-1024.png"
    robots_meta = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow">'
    json_ld = "" if noindex else build_json_ld(page_type, full_title, description, canonical, extra_json_ld)
    cf_snippet = (
        f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
        f'data-cf-beacon=\'{{"token": "{CF_BEACON_TOKEN}"}}\'></script>'
        if (CF_BEACON_TOKEN and not preview)
        else ""
    )
    scripts = [app_js_url] + [asset_href(s, depth, preview) for s in (extra_scripts or [])]
    scripts_html = "".join(f'<script src="{esc(src)}" defer></script>' for src in scripts)
    content = (
        '<a class="skip-link" href="#conteudo-principal">Ir para o conteúdo principal</a>'
        + render_topbar()
        + render_header(current_slug, depth, preview)
        + f'<main id="conteudo-principal">{body_html}</main>'
        + render_footer(depth, preview)
    )
    sprite = extract_used_sprite(content)
    return (
        '<!DOCTYPE html><html lang="pt-BR"><head>'
        '<meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{esc(full_title)}</title>'
        f'<meta name="description" content="{esc(description)}">'
        f'{robots_meta}'
        f'<link rel="canonical" href="{esc(canonical)}">'
        '<meta property="og:locale" content="pt_BR">'
        '<meta property="og:type" content="website">'
        f'<meta property="og:title" content="{esc(full_title)}">'
        f'<meta property="og:description" content="{esc(description)}">'
        f'<meta property="og:url" content="{esc(canonical)}">'
        f'<meta property="og:image" content="{esc(og_image)}">'
        f'<link rel="icon" type="image/svg+xml" href="{esc(favicon_svg)}">'
        f'<link rel="icon" type="image/png" sizes="32x32" href="{esc(favicon_32)}">'
        f'<link rel="icon" type="image/png" sizes="16x16" href="{esc(favicon_16)}">'
        f'<link rel="alternate icon" href="{esc(favicon_ico)}">'
        f'<link rel="apple-touch-icon" sizes="180x180" href="{esc(apple_icon)}">'
        f'<link rel="manifest" href="{esc(manifest_url)}">'
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=Work+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
        f'<link rel="stylesheet" href="{esc(style_url)}">'
        f'{json_ld}'
        '</head>'
        '<body>'
        f'{sprite}'
        f'{content}'
        f'{scripts_html}'
        f'{cf_snippet}'
        '</body></html>'
    )
