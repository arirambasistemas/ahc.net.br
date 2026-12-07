#!/usr/bin/env python3
"""Gerador estático do Açaí Hacker Club.

Uso:
  python3 build.py            -> dist/ (produção, links limpos)
  python3 build.py --preview  -> preview/ (links relativos com index.html)
"""
import pathlib
import shutil
import sys

from generator.builders import build_all_pages
from generator.config import DOMAIN, ROOT, SITE_URL, UPDATED_ISO


def _copy_tree(src: pathlib.Path, dst: pathlib.Path) -> None:
    if not src.exists():
        return
    dst.mkdir(parents=True, exist_ok=True)
    for item in src.iterdir():
        target = dst / item.name
        if item.is_dir():
            _copy_tree(item, target)
        else:
            shutil.copy2(item, target)


def build_site(out_dir: pathlib.Path | None = None, preview: bool = False) -> pathlib.Path:
    target = out_dir or (ROOT / ("preview" if preview else "dist"))
    if target.exists():
        for child in target.iterdir():
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    else:
        target.mkdir(parents=True, exist_ok=True)

    # Copia ativos estáticos (parts/, brand/)
    assets_dir = target / "assets"
    _copy_tree(ROOT / "parts", assets_dir)
    _copy_tree(ROOT / "brand" / "emblems", assets_dir / "emblems")
    _copy_tree(ROOT / "brand" / "illustrations", assets_dir / "illustrations")
    _copy_tree(ROOT / "brand" / "favicon", target)

    # Gera páginas HTML e coleta rotas indexáveis
    urls = build_all_pages(target, preview=preview)

    # Arquivos de infraestrutura GitHub Pages e SEO
    (target / "CNAME").write_text(f"{DOMAIN}\n", encoding="utf-8")
    (target / ".nojekyll").write_text("", encoding="utf-8")
    (target / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )
    sitemap_entries = "\n".join(
        f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{UPDATED_ISO}</lastmod></url>"
        for u in sorted(set(urls))
    )
    (target / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_entries}\n"
        "</urlset>\n",
        encoding="utf-8",
    )
    return target


if __name__ == "__main__":
    is_preview = "--preview" in sys.argv
    out = build_site(preview=is_preview)
    print(f"Site gerado em: {out}")
