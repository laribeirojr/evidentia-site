#!/usr/bin/env python3
"""Monta o site do Evidentia em ``site/_site/`` e o confere.

O site é só em português do Brasil. Cada página é um modelo HTML de ``site/src/`` (com os trechos comuns de
``site/src/_partials/``) preenchido com os valores de :data:`PAGES` e de ``site/site.toml``. As telas de
``site/src/assets/telas/`` são capturas reais da interface web do Evidentia, com dados ILUSTRATIVOS
(``tests/web/test_site_screens.py``).

Origem: o gerador do site anterior (``laribeirojr/evidentia-site`` @ 4bc1f4b, ``scripts/build_site.py``), sem o
guia do programa de desktop (Markdown, PDF e telas), que não descreve mais o produto (ADR da Fase 4 em
``.dev-senior/state.json``, decisões de 13/12/2026).

A página ``guias/`` é o índice: os guias em PDF do Evidentia Plus, Pro e Lab (``src/assets/guias/*.pdf``; páginas e
tamanho lidos do arquivo na montagem) e a lista dos vídeos de ``src/assets/videos/`` agrupados pelo campo ``plano`` de ``videos.json``
(sem players). Os players ficam em ``guias/plus/``, ``guias/pro/`` e ``guias/lab/`` (cartões gerados de ``videos.json``,
com a transcrição de cada ``.md``; pôsteres reduzidos de ``scripts/make_posters.py``): uma página por produto, porque
os pôsteres dos 19 vídeos juntos estouravam o orçamento de 450 kB de uma página só. Os PDFs do Pro e do Lab estão
ainda sem as figuras com a resposta do modelo de IA instalado no servidor (serão acrescentadas ao guia); as fontes e a geração
ficam em ``site/guias/`` (``build_guias.py``), e ``PDFS_ACEITOS`` fixa nome e SHA-256 dos três PDFs publicados.

A montagem falha com: link local quebrado (inclui ``poster``, ``<source>`` e ``<track>``), imagem ausente, imagem sem
``alt`` ou com ``width``/``height`` diferentes do arquivo, JSON-LD inválido, recurso de terceiros (script, folha de
estilo, imagem, vídeo, legenda), página acima do orçamento de tamanho (os pôsteres contam; a 404 também é conferida,
numa cópia com caminhos relativos), vídeo de ``videos.json`` sem ``plano``, ``.mp4``/``.vtt``/``.jpg``/``.md``, ``.mp4`` acima de
25 MB, ``.vtt`` que não começa por ``WEBVTT`` ou sem nenhuma fala, ``videos.json`` e a pasta divergentes, PDF em ``_site/`` que
não seja um dos três aceitos (por nome e SHA-256), ou
trecho da lista de confidencialidade (``site/scripts/banned.txt``, uma expressão regular por linha, fora do git; sem
ele a conferência é pulada e o resumo diz isso). Os testes em ``tests/site/`` rodam esta montagem e conferem a página
num Chrome real.

    python site/scripts/build_site.py            # monta e confere
    python site/scripts/build_site.py --serve    # ... e serve _site/ em http://localhost:8000/

Ambiente (opcional, fora da publicação):
    SITE_ORIGIN     https://laribeirojr.github.io
    SITE_BASE_PATH  /evidentia-site   (vazio para domínio próprio)

Componentes da ampliação das telas e das perguntas adaptados do MDraft (MIT, ``site/LICENSE-MDraft.txt``); o visual
(tema escuro, fonte do sistema, cartões) é o do modelo de agência de IA escolhido em 14/12/2026, em azul do Evidentia.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import html
import json
import os
import re
import shutil
import sys
import tomllib
import zlib
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image  # só para ler o tamanho real das imagens (width/height sem salto de layout)

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "_site"
CONFIG = tomllib.loads((ROOT / "site.toml").read_text(encoding="utf-8"))

ORIGIN = str(os.environ.get("SITE_ORIGIN") or CONFIG["site"]["origin"]).rstrip("/")
BASE = str(os.environ.get("SITE_BASE_PATH", CONFIG["site"]["base_path"])).strip()
BASE = "" if BASE in ("", "/") else "/" + BASE.strip("/")
SITE_URL = f"{ORIGIN}{BASE}/"
PAGE_BUDGET = 450_000  # bytes de HTML + CSS + JS + imagens carregadas de imediato (as de loading="lazy" não contam)
CONTACT_URL = CONFIG["evidentia"].get("contact_url", "").strip()
OWNER = CONFIG["evidentia"].get("owner", "").strip()
PHONE = re.sub(r"\D", "", CONFIG["evidentia"].get("contact_phone", ""))  # só dígitos, com DDD
#: campo sem dado real (versão piloto): selo visível para os colegas; a montagem conta e lista os que sobram
XXX = '<span class="xxx">XXX</span>'

#: (modelo, destino, título, descrição, valores próprios da página). O destino define a rota: ``plus/index.html`` é
#: servido em ``/plus/``. Os três ``guias/<plano>/`` usam o mesmo modelo (``guias-produto.html``) e existem por causa do
#: orçamento de tamanho: os pôsteres dos 19 vídeos juntos estouravam os 450 kB de uma página só, então a página
#: ``guias/`` é o índice (guias e lista dos vídeos, sem players) e cada produto tem a sua página com os players.
PAGES = [
    ("index.html", "index.html",
     "Evidentia: dados da Lei do Bem organizados, auditados e prontos para entregar",
     "Evidentia Plus, Pro e Lab: coleta, evidências, trilha de auditoria e exportação dos dados "
     "da Lei do Bem, na web, para empresas e consultorias, com copiloto de IA (Pro) e estimativas para a equipe (Lab).", {}),
    ("plus.html", "plus/index.html",
     "Evidentia Plus: gestão dos dados da Lei do Bem na web",
     "Projetos, dispêndios, evidências com versões e SHA-256, importação de planilhas e NF-e, trilha "
     "de auditoria e exportação em seis formatos, com cada empresa isolada no banco de dados.", {}),
    ("pro.html", "pro/index.html",
     "Evidentia Pro: o Evidentia Plus com copiloto de IA",
     "Tudo do Evidentia Plus e um copiloto de IA, feito para rodar com modelo no próprio servidor, que responde sobre o "
     "ano-base e rascunha os textos do FORMP&D como propostas, com aceite da empresa e cota mensal.", {}),
    ("lab.html", "lab/index.html",
     "Evidentia Lab: o Evidentia Pro com sete abas de estimativa",
     "O Evidentia Pro com sete abas de estimativa: risco de glosa, cenários fiscais, novidade, grafo, TRL/MRL, "
     "ingestão e revisor simulado.", {}),
    ("guias.html", "guias/index.html",
     "Guias e vídeos do Evidentia: Plus, Pro e Lab",
     "Os guias em PDF do Evidentia Plus, Pro e Lab e os vídeos narrados, com legendas e transcrição, agrupados por "
     "versão. As figuras com a resposta do modelo de IA instalado no servidor serão acrescentadas aos guias do Pro e do Lab.", {}),
    ("guias-produto.html", "guias/plus/index.html",
     "Guia e vídeos do Evidentia Plus",
     "O guia do usuário do Evidentia Plus em PDF e os vídeos do Plus, com legendas e transcrição: primeiros passos, "
     "projetos e dispêndios, evidências, importação, busca, exportação e FORMP&D.", {"PLANO": "plus"}),
    ("guias-produto.html", "guias/pro/index.html",
     "Guia e vídeos do Evidentia Pro: copiloto, consentimento e propostas",
     "O guia do Evidentia Pro em PDF e vídeos narrados, com legendas e transcrição: o consentimento "
     "da empresa, a cota de uso e as propostas.", {"PLANO": "pro"}),
    ("guias-produto.html", "guias/lab/index.html",
     "Guia e vídeos do Evidentia Lab: estimativas para a Lei do Bem",
     "O guia do Evidentia Lab em PDF e vídeos narrados, com legendas e transcrição: risco de glosa, "
     "cenários, novidade, grafo, TRL/MRL, ingestão e revisor simulado.",
     {"PLANO": "lab"}),
]
GUIDE = SRC / "assets" / "guias" / "Evidentia-Plus-guia-do-usuario.pdf"
#: os ÚNICOS PDFs publicados, por nome e SHA-256 (pack_publish.py repete esta tabela; tests/site confere que são iguais).
#: Um PDF novo, ou um destes regerado (o WeasyPrint não é determinístico), só entra depois de o responsável conferir o
#: arquivo e trocar o hash aqui e em pack_publish.py: é a trava contra publicar um PDF com o conteúdo errado.
PDFS_ACEITOS = {
    "Evidentia-Plus-guia-do-usuario.pdf": "accc7afdee1d7ed65322f2af3611f1404ce0af6e69b3755873fc2a97c621c8a4",
    "Evidentia-Pro-guia-do-usuario.pdf": "bf294d30476260953ff2f023ced21b36130b97449311c12cde232ee7e1acd69e",
    "Evidentia-Lab-guia-do-usuario.pdf": "8e3f8b1e600de2715ceb6a85accd0bd218e81b924ecc0ad5d04abdcc605d9e48",
}
VIDEOS = SRC / "assets" / "videos"
MAX_MP4 = 25_000_000  # bytes: cada vídeo baixa sob demanda, mas um arquivo grande assim indica codificação errada

ROBOTS = "index, follow, max-image-preview:large"
#: rótulo e destino dos botões "de contato": com canal comercial definido, a demonstração; sem ele, a tabela comparativa
#: (nenhum botão aponta para uma seção que só diz "em preparação")
CTA_HREF = html.escape(CONTACT_URL) if CONTACT_URL else "{{ROOT}}#comparar"
CTA_LABEL = "Agendar uma demonstração" if CONTACT_URL else "Comparar as versões"

#: ícones de traço (estilo lucide, desenhados à mão; ISC), em grade de 24×24. Cada um vira um <svg> inline com a cor,
#: a espessura e o tamanho como ATRIBUTOS do próprio elemento: mesmo se o CSS não carregar, o ícone é um contorno na
#: cor do texto, nunca uma mancha preta (o problema do sprite <use> do visual anterior). Nos modelos: {{ICON_NOME}}.
ICONS = {
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6l7-3z"/><path d="m9 12 2 2 4-4"/>',
    "file_check": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>'
                  '<path d="m9 15 2 2 4-4"/>',
    "upload": '<path d="M12 15V4"/><path d="m7 9 5-5 5 5"/><path d="M5 20h14"/>',
    "download": '<path d="M12 4v11"/><path d="m7 11 5 5 5-5"/><path d="M5 20h14"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "clipboard": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 2h6v4H9z"/><path d="m9 14 2 2 4-4"/>',
    "database": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6"/>'
                '<path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "hash": '<path d="M5 9h14M5 15h14M10 4 8 20M16 4l-2 16"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7"/>'
             '<path d="M18 14.5a6.5 6.5 0 0 1 3.5 5.5"/>',
    "chat": '<path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-8l-5 4v-4H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/>',
    "sparkles": '<path d="M11 3l1.9 5.1L18 10l-5.1 1.9L11 17l-1.9-5.1L4 10l5.1-1.9z"/><path d="M19 15v5M16.5 17.5h5"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5z"/><path d="m3 13 9 5 9-5"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "gauge": '<path d="M4 18a8 8 0 1 1 16 0"/><path d="m12 18 4-5"/>',
    "flask": '<path d="M9 3h6"/><path d="M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 15h9"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7"/>',
    "check_circle": '<circle cx="12" cy="12" r="9"/><path d="m8 12.5 3 3 5-6"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/>'
              '<path d="M7 7.5h.01M7 16.5h.01"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2'
           'M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "moon": '<path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5 8.5 8.5 0 1 0 20.5 14.5Z"/>',
}


def icon(name: str) -> str:
    return ('<svg class="ic" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
            f"{ICONS[name]}</svg>")


failures: list[str] = []
skipped: list[str] = []


def check(ok: bool, msg: str, quiet: bool = False) -> bool:
    if not ok or not quiet:
        print(("  PASS  " if ok else "  FAIL  ") + msg)
    if not ok:
        failures.append(msg)
    return ok


def partial(name: str) -> str:
    return (SRC / "_partials" / f"{name}.html").read_text(encoding="utf-8")


def fill(text: str, values: dict) -> str:
    """Inclui os ``{{> trecho}}`` e depois os ``{{CHAVE}}`` (repetido até estabilizar: trechos usam valores)."""
    for _ in range(5):
        text = re.sub(r"\{\{>\s*([\w-]+)\s*\}\}", lambda m: partial(m.group(1)), text)
        new = re.sub(r"\{\{([A-Z_0-9]+)\}\}", lambda m: str(values.get(m.group(1), m.group(0))), text)
        if new == text:
            break
        text = new
    left = sorted(set(re.findall(r"\{\{[^}]+\}\}", text)))
    check(not left, f"placeholders não preenchidos {left}" if left else "placeholders preenchidos", quiet=not left)
    return text


def contact_block() -> str:
    """O canal comercial vem de ``site.toml``; vazio, a seção diz que ele está sendo preparado (nada inventado)."""
    if CONTACT_URL:
        lines = []
        if CONTACT_URL.startswith("mailto:"):
            addr = CONTACT_URL.removeprefix("mailto:")
            lines.append(f'<li>{icon("mail")}E-mail: <a href="{html.escape(CONTACT_URL)}">{html.escape(addr)}</a></li>')
        if len(PHONE) in (10, 11):  # (DD) 9XXXX-XXXX ou (DD) XXXX-XXXX
            shown = f"({PHONE[:2]}) {PHONE[2:-4]}-{PHONE[-4:]}"
            lines.append(f'<li>{icon("phone")}Telefone: <a href="tel:+55{PHONE}">{shown}</a></li>')
        facts = ('          <ul class="facts">' + "".join(lines) + "</ul>\n") if lines else ""
        return (f'{facts}          <div class="actions actions-center"><a class="btn btn-primary btn-arrow" href="{CTA_HREF}">'
                f"{CTA_LABEL}</a></div>")
    return (f'          <p class="notice">{XXX} Canal de contato (formulário ou e-mail) a definir. Quando existir, ele aparece '
            "aqui.</p>")


def contact_lead() -> str:
    """Só promete demonstração quando existe canal para pedi-la."""
    if CONTACT_URL:
        return "Uma demonstração para empresas, consultorias e especialistas em Lei do Bem."
    return "Para empresas, consultorias e especialistas em Lei do Bem."


def contact_footer() -> str:
    """Link \"Contato\" do rodapé só existe com canal comercial (sem ele, a seção não tem para onde levar)."""
    return '              <li><a href="{{ROOT}}#contato">Contato</a></li>' if CONTACT_URL else ""


def values(dst: str, title: str, description: str) -> dict[str, object]:
    depth = dst.count("/")
    rel = "../" * depth or "./"
    url_path = dst.removesuffix("index.html")
    v: dict[str, object] = {"ROOT": rel, "AROOT": rel, "TITLE": html.escape(title), "DESCRIPTION": html.escape(description),
         "SITE_URL": SITE_URL, "CANONICAL": SITE_URL + url_path, "ROBOTS": ROBOTS,
         "CANONICAL_LINK": f'<link rel="canonical" href="{SITE_URL + url_path}" />',
         "CTA_HREF": CTA_HREF, "CTA_LABEL": CTA_LABEL, "OG_IMAGE": SITE_URL + "assets/og.png",
         "YEAR": str(_dt.date.today().year), "CONTACT_BLOCK": contact_block(), "CONTACT_LEAD": contact_lead(),
         "CONTACT_FOOTER": contact_footer(), "OWNER": html.escape(OWNER) if OWNER else XXX,
         "OWNER_NOTE": "" if OWNER else " (razão social e CNPJ)",
         # células da tabela comparativa: o símbolo para quem vê, a palavra para o leitor de tela
         "YES": '<span aria-hidden="true">✓</span><span class="sr-only">Incluído</span>',
         "NO": '<span aria-hidden="true">–</span><span class="sr-only">Não incluído</span>',
         # versão no endereço do CSS e do JS (8 primeiros hex do SHA-256): o Pages manda max-age=600 e o navegador
         # misturava HTML novo com CSS antigo (cartão do Lab sem estilo); com o hash no endereço, mudou o arquivo, muda o link
         "CSS_V": hashlib.sha256((SRC / "styles.css").read_bytes()).hexdigest()[:8],
         "JS_V": hashlib.sha256((SRC / "site.js").read_bytes()).hexdigest()[:8]}
    v.update({f"ICON_{k.upper()}": icon(k) for k in ICONS})
    for f in sorted((SRC / "assets" / "telas").glob("*.webp")):  # IW_PAINEL, IH_PAINEL, ...
        with Image.open(f) as pic:
            key = f.stem.upper().replace("-", "_")
            v[f"IW_{key}"], v[f"IH_{key}"] = pic.size
    return v


# ------------------------------------------------------------------ guias e vídeos
def _inflate(raw: bytes) -> bytes:
    try:
        return zlib.decompressobj().decompress(raw)
    except zlib.error:
        return b""


def pdf_pages(path: Path) -> int:
    """Páginas do PDF sem dependência nova (o runner do GitHub não tem ``pdfinfo``): conta os objetos ``/Type /Page``
    soltos e dentro dos fluxos de objetos compactados (o WeasyPrint grava as páginas neles). 0 = não achou: a página
    omite a contagem em vez de mostrar um número errado."""
    data = path.read_bytes()
    chunks = [data] + [_inflate(m.group(1))
                       for m in re.finditer(rb"/Type\s*/ObjStm\b.*?stream\r?\n(.*?)endstream", data, re.S)]
    return sum(len(re.findall(rb"/Type\s*/Page(?![A-Za-z])", c)) for c in chunks)


def mb(n: int) -> str:
    return f"{n / 1e6:.1f} MB".replace(".", ",")


def duration(seconds: float) -> str:
    m, s = divmod(round(seconds), 60)
    return f"{m} min {s:02d} s" if m else f"{s} s"


def transcript(md: str, description: str) -> str:
    """O ``.md`` do vídeo em HTML, sem o preâmbulo (título, descrição e duração, que o cartão já mostra). Cada bloco é
    escapado; ``## Seção`` vira ``<h4>`` (abaixo do ``<h3>`` do vídeo, sem salto de nível)."""
    out = []
    for block in (b.strip() for b in md.split("\n\n")):
        if not block or block.startswith(("# ", "Duração:")) or block == description:
            continue
        if block.startswith("## "):
            out.append(f"<h4>{html.escape(block[3:].strip())}</h4>")
        else:
            out.append(f"<p>{html.escape(' '.join(block.split()))}</p>")
    return "\n".join(out)


def video_card(v: dict, mp4_size: int, md: str, featured: bool) -> str:
    """Um vídeo: ``preload="none"`` (nada do vídeo baixa antes do clique), sem autoplay nem loop, legenda pt-BR ligada,
    pôster reduzido (``make_posters.py``) e a transcrição completa num ``<details>``, que funciona sem JS."""
    slug, title = v["slug"], html.escape(v["titulo"])
    base = "{{AROOT}}assets/videos/"
    mp4 = base + html.escape(v["arquivos"]["mp4"])
    return f"""<article class="card video-card{' video-featured' if featured else ''}" id="{slug}">
            <video controls preload="none" playsinline poster="{base}posters/{slug}.webp" width="1280" height="720"
                   aria-labelledby="{slug}-title">
              <source src="{mp4}" type="video/mp4" />
              <track kind="captions" srclang="pt-BR" label="Português" src="{base}{html.escape(v['arquivos']['vtt'])}" default />
              <p>Este navegador não toca o vídeo. <a href="{mp4}">Baixe o arquivo MP4</a>.</p>
            </video>
            <div class="video-body">
              <h3 id="{slug}-title">{title}</h3>
              <p>{html.escape(v['descricao'])}</p>
              <p class="video-meta">{duration(v['duracao_s'])} · {mb(mp4_size)} · <a href="{mp4}" download>Baixar o MP4</a></p>
              <div class="faq transcript">
                <details>
                  <summary>Transcrição completa</summary>
{transcript(md, v['descricao'])}
                </details>
              </div>
            </div>
          </article>"""


PLANOS = ("plus", "pro", "lab")
#: textos das três páginas ``guias/<plano>/``: nome, ícone, destaque do título, abertura, cartão do guia e nota dos vídeos
PLANO_TEXTO = {
    "plus": {
        "nome": "Evidentia Plus", "icon": "layers",
        "h1": 'Guia e vídeos do <span class="accent">Evidentia Plus.</span>',
        "lead": "O guia do usuário do Evidentia Plus em PDF e vídeos curtos, com legendas e transcrição, que mostram o uso passo a passo, "
                "do primeiro acesso à exportação. Tudo neste site, para ler ou baixar.",
        "videos_h2": 'O Evidentia Plus <span class="accent">em uso.</span>',
        "nota": "",
        "guia": """<article class="card feature-card">
              <span class="icon-box">{{ICON_DOWNLOAD}}</span>
              <h3>Guia do usuário do Evidentia Plus</h3>
              <p class="video-meta">{{GUIDE_META}}</p>
              <p>O que ele cobre:</p>
              <ul class="dots guide-chapters">
                <li>como usar o guia e os conceitos em linguagem simples (ano-base, projeto, dispêndio, evidência, proposta);</li>
                <li>primeiro acesso e como conhecer a tela; o painel e as pendências;</li>
                <li>projetos, com os campos do FORMP&amp;D, os limites de caracteres e as subseções (cooperação, universidade e instituição de pesquisa, inventor, micro e pequena empresa, serviços, material), e a análise preliminar;</li>
                <li>dispêndios e importação de arquivos (CSV e NF-e); as abas &ldquo;FORMP&amp;D do ano&rdquo; e &ldquo;Relatório FORMP&amp;D&rdquo;;</li>
                <li>evidências com versões e SHA-256; busca; propostas; exportar;</li>
                <li>roteiros por papel (empresa, consultoria, especialista, administrador);</li>
                <li>segurança e privacidade; perguntas frequentes; solução de problemas; glossário e consulta rápida.</li>
              </ul>
              <p>As figuras do guia mostram dados ILUSTRATIVOS.</p>
              <div class="actions">
                <a class="btn btn-primary" href="{{GUIDE_HREF}}">{{ICON_DOWNLOAD}}Baixar o guia (PDF)</a>
              </div>
            </article>""",
    },
    "pro": {
        "nome": "Evidentia Pro", "icon": "chat",
        "h1": 'Guia e vídeos do <span class="accent">Evidentia Pro.</span>',
        "lead": "O guia do Pro em PDF e vídeos curtos, com legendas e transcrição, sobre o que o Pro "
                "acrescenta ao Plus: o consentimento da empresa, a cota de uso e as propostas.",
        "videos_h2": 'O copiloto, o aceite <span class="accent">e as propostas.</span>',
        "nota": "Nenhum destes vídeos mostra uma resposta do copiloto: a instalação usada na gravação não tem o modelo "
                "instalado, e uma resposta simulada enganaria você sobre o que esperar.",
        "guia": """<article class="card feature-card">
              <span class="icon-box">{{ICON_DOWNLOAD}}</span>
              <h3>Guia do Evidentia Pro</h3>
              <p class="video-meta">{{GUIDE_META_PRO}}</p>
              <p>Cobre a aba Copiloto: o consentimento, a cota mensal, as perguntas, os rascunhos do FORMP&amp;D e o que chega ao modelo. As figuras mostram dados ILUSTRATIVOS.</p>
              <p class="notice videos-note">As figuras com a resposta do modelo de IA instalado no servidor serão acrescentadas ao guia. Onde elas faltam, o guia traz um quadro &ldquo;Captura a fazer no servidor&rdquo;; nenhuma resposta foi simulada.</p>
              <p>O <a href="{{ROOT}}guias/plus/">guia do Plus</a> vale para o Pro em tudo o que não é o copiloto: o Pro tem todas as funções do Plus.</p>
              <div class="actions">
                <a class="btn btn-primary" href="{{GUIDE_HREF_PRO}}">{{ICON_DOWNLOAD}}Baixar o guia (PDF)</a>
                <a class="btn btn-outline" href="{{ROOT}}pro/">Conhecer o Pro</a>
                <a class="btn btn-outline" href="{{ROOT}}guias/plus/">Guia do Plus</a>
              </div>
            </article>""",
    },
    "lab": {
        "nome": "Evidentia Lab", "icon": "flask",
        "h1": 'Guia e vídeos do <span class="accent">Evidentia Lab.</span>',
        "lead": "O guia do Lab em PDF e vídeos curtos, com legendas e transcrição, sobre as sete abas "
                "de estimativa para a equipe.",
        "videos_h2": 'As estimativas, <span class="accent">aba por aba.</span>',
        "nota": "As telas são de uma instalação ILUSTRATIVA, com dados ilustrativos. O revisor simulado aparece no modo "
                "local, com regras fixas e sem IA; o modo com modelo de IA não foi gravado. Tudo no Lab é estimativa "
                "para a equipe, e não parecer do MCTI.",
        "guia": """<article class="card feature-card">
              <span class="icon-box">{{ICON_DOWNLOAD}}</span>
              <h3>Guia do Evidentia Lab</h3>
              <p class="video-meta">{{GUIDE_META_LAB}}</p>
              <p>Aba por aba, o que cada cálculo faz e o que ele não prova. As figuras mostram dados ILUSTRATIVOS.</p>
              <p class="notice videos-note">As figuras com a resposta do modelo de IA instalado no servidor serão acrescentadas ao guia, a do revisor com modelo entre elas; nenhuma resposta foi simulada.</p>
              <p>O <a href="{{ROOT}}guias/plus/">guia do Plus</a> vale para o Lab em tudo o que não são as abas de estimativa: o Lab tem todas as funções do Plus e do Pro.</p>
              <div class="actions">
                <a class="btn btn-primary" href="{{GUIDE_HREF_LAB}}">{{ICON_DOWNLOAD}}Baixar o guia (PDF)</a>
                <a class="btn btn-outline" href="{{ROOT}}lab/">Conhecer o Lab</a>
                <a class="btn btn-outline" href="{{ROOT}}guias/plus/">Guia do Plus</a>
              </div>
            </article>""",
    },
}


def iso_duration(seconds: float) -> str:
    m, s = divmod(round(seconds), 60)
    return f"PT{m}M{s:02d}S"


def video_list(entries: list[dict]) -> str:
    """Lista simples (título, duração, link para o cartão na página do produto): o índice dos vídeos, sem players."""
    items = "".join(f'<li><a href="{{{{AROOT}}}}guias/{v["plano"]}/#{v["slug"]}">{html.escape(v["titulo"])}</a> '
                    f'<span class="video-meta">{duration(v["duracao_s"])}</span></li>\n' for v in entries)
    return f'<ul class="video-list">\n{items}</ul>'


def video_jsonld(plano: str, entries: list[dict]) -> str:
    """``VideoObject`` de cada vídeo da página (sem ``uploadDate``: o projeto não registra a data de publicação e a
    montagem não a inventa) e o ``BreadcrumbList``. Em JSON válido: a montagem confere."""
    base = f"{SITE_URL}guias/{plano}/"
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE_URL},
        {"@type": "ListItem", "position": 2, "name": "Guias e vídeos", "item": f"{SITE_URL}guias/"},
        {"@type": "ListItem", "position": 3, "name": PLANO_TEXTO[plano]["nome"], "item": base}]}]
    for v in entries:
        graph.append({"@type": "VideoObject", "@id": f"{base}#{v['slug']}", "name": v["titulo"],
                      "description": v["descricao"], "inLanguage": "pt-BR", "duration": iso_duration(v["duracao_s"]),
                      "thumbnailUrl": f"{SITE_URL}assets/videos/posters/{v['slug']}.webp",
                      "contentUrl": f"{SITE_URL}assets/videos/{v['arquivos']['mp4']}"})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def media() -> dict[str, str]:
    """Valores das páginas de guias: os três guias em PDF (tamanho e páginas lidos do arquivo), o índice de vídeos de cada
    plano (``VIDEO_LIST_<PLANO>``, para ``guias/`` e para as páginas dos produtos) e, por plano, os cartões dos players
    (``CARDS``), na ordem de ``videos.json`` (a propaganda é o destaque). Confere aqui o que o navegador só descobriria
    tarde: arquivos faltando ou sobrando, ``.mp4`` grande demais, ``.vtt`` que não é WebVTT (ou sem nenhuma fala) e
    vídeo sem ``plano``."""
    entries = json.loads((VIDEOS / "videos.json").read_text(encoding="utf-8"))
    listed = {f for v in entries for f in v["arquivos"].values()}
    present = {p.name for p in VIDEOS.iterdir() if p.is_file() and p.name != "videos.json"}  # posters/ é pasta
    check(listed == present, "videos.json e a pasta de vídeos têm os mesmos arquivos"
          + (f" — sem entrada {sorted(present - listed)}, sem arquivo {sorted(listed - present)}"
             if listed != present else ""))
    problems = [f"{v['slug']} com plano {v.get('plano')!r}" for v in entries if v.get("plano") not in PLANOS]
    by_plan: dict[str, list[dict]] = {k: [] for k in PLANOS}
    cards: dict[str, tuple[list[str], list[str]]] = {k: ([], []) for k in PLANOS}
    for v in entries:
        if v.get("plano") not in PLANOS:
            continue
        files = {k: v["arquivos"].get(k, "") for k in ("mp4", "vtt", "jpg", "md")}
        missing = [k for k, name in files.items() if not name or not (VIDEOS / name).is_file()]
        if missing:
            problems.append(f"{v['slug']} sem {missing}")
            continue
        size = (VIDEOS / files["mp4"]).stat().st_size
        if size > MAX_MP4:
            problems.append(f"{files['mp4']} tem {mb(size)} (máximo {mb(MAX_MP4)})")
        vtt = (VIDEOS / files["vtt"]).read_text(encoding="utf-8").lstrip("\ufeff")
        if not vtt.startswith("WEBVTT"):
            problems.append(f"{files['vtt']} não começa por WEBVTT")
        elif "-->" not in vtt:
            problems.append(f"{files['vtt']} não tem nenhuma fala (marca de tempo -->)")
        card = video_card(v, size, (VIDEOS / files["md"]).read_text(encoding="utf-8"), v.get("tipo") == "propaganda")
        by_plan[v["plano"]].append(v)
        cards[v["plano"]][0 if v.get("tipo") == "propaganda" else 1].append(card)
    check(not problems, f"{len(entries)} vídeos: plano, mp4 (até {mb(MAX_MP4)}), vtt (WEBVTT com falas), jpg e md presentes"
          + (f" — {problems}" if problems else ""))
    out = {"_ENTRIES": by_plan, "_CARDS": cards}
    for k in PLANOS:  # GUIDE_HREF_<PLANO> e GUIDE_META_<PLANO> ("PDF · 26 páginas · 1,6 MB"), lidos do arquivo
        pdf = SRC / "assets" / "guias" / f"Evidentia-{k.capitalize()}-guia-do-usuario.pdf"
        pages = pdf_pages(pdf)
        out[f"GUIDE_HREF_{k.upper()}"] = "{{AROOT}}assets/guias/" + pdf.name
        out[f"GUIDE_META_{k.upper()}"] = " · ".join(["PDF"] + ([f"{pages} páginas"] if pages else []) + [mb(pdf.stat().st_size)])
    out["GUIDE_HREF"], out["GUIDE_META"] = out["GUIDE_HREF_PLUS"], out["GUIDE_META_PLUS"]  # nomes antigos: o guia do Plus
    for k in PLANOS:
        out[f"VIDEO_LIST_{k.upper()}"] = video_list(by_plan[k])
        out[f"N_VIDEOS_{k.upper()}"] = str(len(by_plan[k]))
    return out  # type: ignore[return-value]  (_ENTRIES e _CARDS levam estruturas, não texto: só plan_values() as lê)


def plan_values(plano: str, extra: dict) -> dict[str, object]:
    """Valores de ``guias-produto.html`` para o plano: textos, cartão do guia e os players (``extra`` vem de media())."""
    txt = PLANO_TEXTO[plano]
    featured, grid = extra["_CARDS"][plano]
    n = len(extra["_ENTRIES"][plano])
    switch = "\n".join(
        f'                <a class="btn {"btn-primary" if k == plano else "btn-outline"}" href="{{{{ROOT}}}}guias/{k}/"'
        f'{" aria-current=\"page\"" if k == plano else ""}>{PLANO_TEXTO[k]["nome"].removeprefix("Evidentia ")}</a>'
        for k in PLANOS)
    note = f'<p class="notice videos-note">{html.escape(txt["nota"])}</p>\n          ' if txt["nota"] else ""
    return {"PLANO_NOME": txt["nome"], "PLANO_H1": txt["h1"], "PLANO_LEAD": txt["lead"], "PLANO_PILL_ICON": f"{{{{ICON_{txt['icon'].upper()}}}}}",
            "PLANO_GUIA": txt["guia"], "PLANO_VIDEOS_H2": txt["videos_h2"], "PLANO_NOTA": note,
            "PLANO_SWITCH": switch, "PLANO_URL": "{{ROOT}}" + plano + "/", "N_VIDEOS": str(n),
            "VIDEO_FEATURED": "\n".join(featured), "VIDEO_CARDS": "\n".join(grid),
            "JSONLD": video_jsonld(plano, extra["_ENTRIES"][plano])}


# ------------------------------------------------------------------ conferências
#: ``url(http...)``, ``url(//...)`` ou ``@import`` de endereço absoluto (``url(data:...)`` não casa)
REMOTE_URL = re.compile(r"""(?:url\(\s*|@import\s+)["']?(?:https?:)?//""", re.I)


class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.imgs, self.remote, self.jsonld, self._json = [], [], [], [], None
        self.posters: list[str] = []  # o navegador baixa o pôster ao abrir a página, mesmo com preload="none"

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}  # atributo sem valor (ex.: defer) vira ""
        # srcset puxa imagens: URL absoluta ou sem protocolo é terceiro (url() em style/<style> e nos .css: validate)
        if re.search(r"(^|,)\s*(https?:)?//", a.get("srcset", "")):
            self.remote.append(f"<{tag}> srcset")
        if tag == "a" and a.get("href"):
            self.refs.append(a["href"])
        if tag == "link" and a.get("href") and a.get("rel") not in ("canonical", "alternate"):
            self.refs.append(a["href"])
            if a["href"].startswith(("http", "//")):
                self.remote.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
            if a.get("src"):
                self.refs.append(a["src"])
        if tag in ("script", "iframe", "source", "video", "audio", "track") and a.get("src"):
            self.refs.append(a["src"])
            if a["src"].startswith(("http", "//")):
                self.remote.append(a["src"])
        if tag == "video" and a.get("poster"):
            self.refs.append(a["poster"])
            if a["poster"].startswith(("http", "//")):
                self.remote.append(a["poster"])
            else:
                self.posters.append(a["poster"])
        if tag == "script" and a.get("type") == "application/ld+json":
            self._json = []

    def handle_data(self, data):
        if self._json is not None:
            self._json.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._json is not None:
            self.jsonld.append("".join(self._json))
            self._json = None


def validate(pages: dict[str, str]) -> None:
    ids = {rel: set(re.findall(r'\sid="([^"]+)"', text)) for rel, text in pages.items()}
    n_ok = 0
    for rel, text in pages.items():
        s = Scan()
        s.feed(text)
        here = (OUT / rel).parent
        broken = []
        for ref in s.refs:
            if not ref or ref.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            path, _, frag = ref.partition("#")
            path = path.split("?")[0]
            if not path:
                if frag and frag not in ids[rel]:
                    broken.append(ref)
                continue
            target = (here / path).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.is_relative_to(OUT.resolve()) or not target.exists():  # sair de _site/ é link quebrado
                broken.append(ref)
            elif frag:
                key = str(target.relative_to(OUT.resolve()))
                if key in ids and frag not in ids[key]:
                    broken.append(ref)
        ok1 = check(not broken, f"{rel}: links locais resolvem" + (f" — quebrados {broken}" if broken else ""),
                    quiet=True)
        bad = []
        size = len(text.encode())
        for im in s.imgs:
            src = im.get("src", "")
            if not src:
                continue  # a imagem da ampliação (lightbox) recebe o src pelo site.js
            if src.startswith(("http", "//")):
                bad.append(f"{src} (remota)")
                continue
            f = (here / src.split("?")[0]).resolve()
            if not f.exists():
                continue  # já contado como link quebrado
            if im.get("loading") != "lazy":
                size += f.stat().st_size
            if "alt" not in im:
                bad.append(f"{src} sem alt")
            if "width" not in im or "height" not in im:
                bad.append(f"{src} sem width/height")
                continue
            with Image.open(f) as pic:
                if (int(im["width"]), int(im["height"])) != pic.size:
                    bad.append(f"{src} tem {pic.size}, os atributos dizem {im['width']}×{im['height']}")
        for poster in s.posters:  # sem conferir width/height: o <video> diz 1280×720 e o pôster reduzido tem 640×360
            f = (here / poster.split("?")[0]).resolve()
            if f.exists():  # o ausente já é link quebrado
                size += f.stat().st_size
        ok2 = check(not bad, f"{rel}: imagens com tamanho real e alt" + (f" — {bad}" if bad else ""), quiet=True)
        s.remote += [m.group(0) for m in REMOTE_URL.finditer(text)]  # url() em style="" e em <style>
        ok3 = check(not s.remote, f"{rel}: nenhum recurso de terceiros {s.remote}", quiet=True)
        ok4 = True
        for block in s.jsonld:
            try:
                json.loads(block)
            except json.JSONDecodeError:
                ok4 = check(False, f"{rel}: JSON-LD é JSON válido")
        for asset in ("styles.css", "site.js"):
            if asset in text:
                size += (OUT / asset).stat().st_size
        ok5 = check(size <= PAGE_BUDGET, f"{rel}: {size / 1000:.0f} kB dentro do orçamento de "
                    f"{PAGE_BUDGET // 1000} kB", quiet=True)
        n_ok += all((ok1, ok2, ok3, ok4, ok5))
    check(n_ok == len(pages), f"{n_ok} de {len(pages)} páginas: links, imagens, terceiros, JSON-LD e tamanho")
    css_remote = [f"{f.relative_to(OUT)}: {m.group(0)}" for f in sorted(OUT.rglob("*.css"))
                  for m in REMOTE_URL.finditer(f.read_text(encoding="utf-8"))]
    check(not css_remote, f"nenhum recurso de terceiros nos .css {css_remote}", quiet=not css_remote)


def confidentiality(pages: dict[str, str]) -> None:
    """Nada da lista de confidencialidade (nomes de clientes, por exemplo) entra no site público. A lista fica fora
    do git (``.gitignore``) porque contém nomes reais: sem o arquivo a conferência é PULADA, e o resumo diz isso, em
    vez de aparecer como aprovada. Varre o HTML inteiro, com os valores de todos os atributos e o JSON-LD."""
    banned = ROOT / "scripts" / "banned.txt"
    pats = [ln.strip() for ln in banned.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")] if banned.exists() else []
    if not pats:
        msg = "lista de confidencialidade: scripts/banned.txt ausente ou vazio, conferência não feita"
        print("  SKIP  " + msg)
        skipped.append(msg)
        return
    rx = re.compile("|".join(f"(?:{p})" for p in pats), re.I)
    hits = [f"{rel}: {m.group(0)}" for rel, text in pages.items() if (m := rx.search(html.unescape(text)))]
    check(not hits, f"lista de confidencialidade: {len(pats)} padrões, nenhuma página casa"
          + (f" — {hits}" if hits else ""))


# ------------------------------------------------------------------ montagem
def leaked(out: Path) -> list[str]:
    """O que NÃO pode estar em ``out``: pasta ``_pro``/``_lab``; PDF que não seja um dos três de :data:`PDFS_ACEITOS` em
    ``assets/guias/`` com o SHA-256 fixado; e qualquer arquivo, com qualquer nome ou extensão, que repita o conteúdo de um
    deles em outro caminho (renomear não burla a trava). A mesma regra de ``pack_publish.py``."""
    canon = {out / "assets" / "guias" / n: h for n, h in PDFS_ACEITOS.items()}
    hashes = set(PDFS_ACEITOS.values())
    bad = []
    for p in out.rglob("*"):
        sha = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None  # ~120 MB: uma fração de segundo
        if (p.name in ("_pro", "_lab") or (p.suffix.lower() == ".pdf" and canon.get(p) != sha)
                or (sha in hashes and canon.get(p) != sha)):
            bad.append(str(p.relative_to(out)))
    return bad


def build() -> int:
    failures.clear()
    skipped.clear()
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    for item in SRC.iterdir():  # arquivos estáticos; os modelos (.html) e os trechos (_partials) não são copiados
        if item.name.startswith("_") or item.suffix == ".html":
            continue
        (shutil.copytree if item.is_dir() else shutil.copy2)(item, OUT / item.name)
    shutil.copy2(ROOT / "LICENSE-MDraft.txt", OUT / "assets" / "LICENSE-MDraft.txt")
    # só os três PDFs de PDFS_ACEITOS (nome e SHA-256) saem; um PDF regerado e ainda não conferido para a
    # publicação, ou qualquer outro PDF, para a montagem
    leak = leaked(OUT)
    check(not leak, "PDFs de _site/ são só os três guias aceitos (nome e SHA-256)"
          + (f" — fora da regra: {leak} (guia regerado? confira o PDF e troque o hash em PDFS_ACEITOS e em pack_publish.py)" if leak else ""))
    extra = media()  # uma vez só: confere os vídeos e gera os índices e os cartões (as páginas de guias e dos produtos usam)
    pages: dict[str, str] = {}
    for tpl, dst, title, desc, own in PAGES:
        vals = {**values(dst, title, desc), **extra, **(plan_values(own["PLANO"], extra) if "PLANO" in own else {})}
        pages[dst] = fill((SRC / tpl).read_text(encoding="utf-8"), vals)
    # 404: servida em qualquer profundidade, então caminhos absolutos sob a base
    r = f"{BASE}/"
    v404 = values("404.html", "Página não encontrada · Evidentia", "Esta página não existe.")
    # sem canonical (não é uma página a indexar) e com noindex; og:url aponta para o início
    v404.update(ROOT=r, AROOT=r, ROBOTS="noindex", CANONICAL=SITE_URL, CANONICAL_LINK="")
    tpl404 = (SRC / "404.html").read_text(encoding="utf-8")
    pages["404.html"] = fill(tpl404, v404)
    # os caminhos absolutos da 404 não resolvem em disco: a conferência usa uma cópia com caminhos relativos (não gravada)
    check_404 = fill(tpl404, {**v404, "ROOT": "./", "AROOT": "./"})
    for dst, text in pages.items():
        (OUT / dst).parent.mkdir(parents=True, exist_ok=True)
        (OUT / dst).write_text(text, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    urls = [SITE_URL + d.removesuffix("index.html") for d in pages if d != "404.html"]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{html.escape(u)}</loc></url>\n" for u in urls) + "</urlset>\n")
    print(f"{len(pages)} páginas montadas em {OUT.relative_to(ROOT.parent)}/ para {SITE_URL}")
    validate({**{k: v for k, v in pages.items() if k != "404.html"}, "404.html": check_404})
    confidentiality(pages)
    for dst, text in pages.items():  # só informa: o piloto sai com XXX de propósito
        n = text.count('class="xxx"')
        if n:
            print(f"  AVISO {dst}: {n} campo(s) XXX a preencher com dado real")
    if failures:
        print(f"\n{len(failures)} conferência(s) falharam")
        return 1
    print("\ntodas as conferências feitas passaram" + (f" ({len(skipped)} pulada(s): {'; '.join(skipped)})" if skipped else ""))
    return 0


def serve() -> None:
    import functools
    import http.server
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    print("Servindo _site/ em http://localhost:8000/ (Ctrl+C para)")
    http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--serve", action="store_true")
    args = ap.parse_args()
    code = build()
    if args.serve and code == 0:
        serve()
    sys.exit(code)
