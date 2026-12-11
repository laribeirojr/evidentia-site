#!/usr/bin/env python3
"""Import the Evidentia user guide into the site.

The guide is one Markdown file in the Evidentia source (``docs/guide/pt/guia-do-usuario.md``, the same text the PDF
is built from). This script cuts it at each level-1 heading into one page per chapter
(``content/guide/pt/<slug>.md``), writes ``content/guide/contents.json`` (parts and order), converts the
screenshots to WebP (``site/assets/guide/pt/``) and copies the PDF to ``site/downloads/``. Run it at each version:

    python scripts/import_guide.py ../evidentia ../evidentia/docs/materials/out

Nothing here is edited by hand: the guide is written in the Evidentia repository.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

from markdown.extensions.toc import slugify as md_slugify
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "content" / "guide"
SHOTS = ROOT / "site" / "assets" / "guide" / "pt"

# the parts of the site's guide: chapter titles (as in the guide) per part, in order
PARTS = [
    ("Primeiros passos", ["Como usar este guia", "O que é o Evidentia", "A Lei do Bem em cinco minutos",
                          "Instalação e primeiro acesso", "Conceitos básicos", "A janela do Evidentia",
                          "Tutorial: o Evidentia em 30 minutos", "Agenda e prazos"]),
    ("O ciclo da Lei do Bem", ["Etapa 1 · Planejamento e identificação", "Etapa 2 · Execução e gestão contínua",
                               "Etapa 3 · Enquadramento e apuração",
                               "Etapa 4 · Prestação de informações (FORMP&D)", "Etapa 5 · Parecer e contestação",
                               "O ano em uma página"]),
    ("Inteligência e governança", ["Copiloto de IA e propostas", "Governança", "Busca, armazenamento e backup",
                                   "Relatórios e exportações"]),
    ("Referência", ["Formatos de importação", "Linha de comando", "A memória de cálculo explicada",
                    "Atalhos de teclado", "Aparência", "Perguntas frequentes", "Glossário", "Fontes"]),
]
CALLOUT = {"tip": "Dica", "note": "Nota", "warn": "Atenção", "warning": "Atenção",
           "learn": "Neste capítulo você vai aprender a", "recap": "Confira antes de seguir"}
# the printed materials published with the guide (built in the Evidentia repository by tools/build_materials.py)
MATERIALS = ["Evidentia-guia-do-usuario.pdf", "Evidentia-teaser.pdf", "Evidentia-slides.pdf",
             "Evidentia-compilado-de-relatorios.pdf"]


def slugify(text: str) -> str:
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def main(src_repo: Path, pdf: Path | None) -> int:
    """``pdf``: the guide PDF, or the folder with all the printed materials (``docs/materials/out``)."""
    md = (src_repo / "docs" / "guide" / "pt" / "guia-do-usuario.md").read_text(encoding="utf-8")
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    chapters = re.split(r"(?m)^(?=# )", md)
    chapters = [c for c in chapters if c.startswith("# ")]
    titles = [re.match(r"# (.+)", c).group(1).strip() for c in chapters]
    listed = [t for _, ts in PARTS for t in ts]
    missing = sorted(set(titles) ^ set(listed))
    if missing:
        print("chapters not matched between the guide and PARTS:", missing)
        return 1
    slug_of = {t: slugify(t) for t in titles}
    # anchors (pandoc style) → page of the chapter that holds them
    anchor_page = {}
    for t, c in zip(titles, chapters):
        for h in re.findall(r"(?m)^#{1,3} (.+)$", c):
            anchor_page[md_slugify(h, "-")] = slug_of[t]
    shutil.rmtree(GUIDE / "pt", ignore_errors=True)
    (GUIDE / "pt").mkdir(parents=True)
    shutil.rmtree(SHOTS, ignore_errors=True)
    SHOTS.mkdir(parents=True)
    img_dir = src_repo / "docs" / "guide" / "img"
    sizes = {}

    def image(m: re.Match) -> str:
        alt, path = m.group(1), m.group(2)
        name = Path(path).stem
        if name not in sizes:
            with Image.open(img_dir / Path(path).name) as im:
                im = im.convert("RGB")
                if im.width > 1600:
                    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
                im.save(SHOTS / f"{name}.webp", "WEBP", quality=80, method=6)
                sizes[name] = im.size
        w, h = sizes[name]
        return (f"![{alt}](../../assets/guide/pt/{name}.webp)"
                f'{{width="{w}" height="{h}" loading="lazy" decoding="async"}}')

    def callouts(text: str) -> str:
        def repl(m):
            kind = m.group(1)
            body = re.sub(r"(?m)^- \[ \] ", "- ☐ ", m.group(2).strip())
            if kind in ("learn", "recap"):
                return (f'<div class="callout callout-{kind}" markdown="1">\n\n'
                        f'<p class="callout-title">{CALLOUT[kind]}</p>\n\n{body}\n\n</div>')
            return (f'<div class="callout callout-{kind}" markdown="1">\n\n**{CALLOUT[kind]}.** {body}\n\n</div>')
        return re.sub(r"(?ms)^::: (\w+)\n(.*?)\n:::\s*$", repl, text)

    def anchors(m: re.Match) -> str:
        a = m.group(1)
        page = anchor_page.get(a)
        return f"](../{page}/#{a})" if page else m.group(0)

    for t, c in zip(titles, chapters):
        text = re.sub(r"!\[([^\]]*)\]\(([^)]+\.(?:png|jpg|jpeg))\)(\{[^}]*\})?", image, c)
        text = callouts(text)
        text = re.sub(r"\]\(#([^)]+)\)", anchors, text)
        (GUIDE / "pt" / f"{slug_of[t]}.md").write_text(text.rstrip() + "\n", encoding="utf-8")
    contents = {"parts": [{"title": {"pt": p}, "pages": [slug_of[t] for t in ts]} for p, ts in PARTS]}
    (GUIDE / "contents.json").write_text(json.dumps(contents, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    version = re.search(r'__version__\s*=\s*"([^"]+)"',
                        (src_repo / "src" / "evidentia" / "__init__.py").read_text(encoding="utf-8")).group(1)
    if pdf:
        (ROOT / "site" / "downloads").mkdir(parents=True, exist_ok=True)
        if pdf.is_dir():
            for name in MATERIALS:
                shutil.copy2(pdf / name, ROOT / "site" / "downloads" / name)
        else:
            shutil.copy2(pdf, ROOT / "site" / "downloads" / "Evidentia-guia-do-usuario.pdf")
    print(f"{len(titles)} chapters, {len(sizes)} pictures, Evidentia {version}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(a[0]).resolve(), Path(a[1]).resolve() if len(a) > 1 else None))
