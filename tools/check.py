#!/usr/bin/env python3
"""Verificador de integridade pós-build (links internos, âncoras, SEO e acessibilidade)."""
import pathlib
import re
import sys

HREF_RE = re.compile(r'href="([^"]+)"')
ID_RE = re.compile(r'id="([^"]+)"')
IMG_RE = re.compile(r"<img\b[^>]*>")


def check_site(dist_dir: pathlib.Path) -> list[str]:
    errors: list[str] = []
    if not dist_dir.exists():
        return [f"Diretório não encontrado: {dist_dir}"]

    for required in ["index.html", "404.html", "sitemap.xml", "robots.txt", "llms.txt", "CNAME", ".nojekyll"]:
        if not (dist_dir / required).exists():
            errors.append(f"Arquivo obrigatório ausente: {required}")

    html_files = list(dist_dir.rglob("*.html"))
    if not html_files:
        errors.append("Nenhum arquivo HTML gerado.")
        return errors

    ids_by_file: dict[pathlib.Path, set[str]] = {}
    for f in html_files:
        text = f.read_text(encoding="utf-8")
        ids_by_file[f] = set(ID_RE.findall(text))
        if "<title>" not in text or "</title>" not in text:
            errors.append(f"{f.relative_to(dist_dir)}: <title> ausente")
        if 'name="description"' not in text:
            errors.append(f"{f.relative_to(dist_dir)}: meta description ausente")
        is_404 = f.relative_to(dist_dir).as_posix() == "404.html"
        if not is_404 and 'rel="canonical"' not in text:
            errors.append(f"{f.relative_to(dist_dir)}: link canonical ausente")
        if is_404 and not re.search(r'<meta name="robots" content="noindex(?:,|\s).*?">', text):
            errors.append("404.html: deve permanecer fora do índice com noindex")
        for img_tag in IMG_RE.findall(text):
            if "alt=" not in img_tag:
                errors.append(f"{f.relative_to(dist_dir)}: <img> sem atributo alt: {img_tag[:60]}")

    for f in html_files:
        text = f.read_text(encoding="utf-8")
        for href in HREF_RE.findall(text):
            if href.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            path_part, _, frag = href.partition("#")
            if not path_part:
                if frag and frag not in ids_by_file[f]:
                    errors.append(f"{f.relative_to(dist_dir)}: âncora inexistente #{frag}")
                continue
            if path_part.startswith("/"):
                target = dist_dir / path_part.lstrip("/")
            else:
                target = (f.parent / path_part).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                errors.append(f"{f.relative_to(dist_dir)}: link quebrado -> {href}")
                continue
            if frag and target in ids_by_file and frag not in ids_by_file[target]:
                errors.append(f"{f.relative_to(dist_dir)}: âncora #{frag} ausente em {href}")

    return errors


if __name__ == "__main__":
    target = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "dist").resolve()
    errs = check_site(target)
    if errs:
        print("Falhas encontradas:")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print(f"Verificação concluída sem erros em: {target}")
