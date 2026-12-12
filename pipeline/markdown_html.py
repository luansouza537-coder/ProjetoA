"""Conversor mínimo de markdown para HTML (o subconjunto usado nos relatórios do motor)."""
from __future__ import annotations

import html
import re


def _inline(t: str) -> str:
    t = html.escape(t, quote=False)

    def codigo(m):
        c = m.group(1)
        if c and set(c) <= {"█", "░"}:                     # barra de score desenhada com blocos
            pct = 100 * c.count("█") / len(c)
            return f'<span class="barra" aria-hidden="true"><i style="width:{pct:.0f}%"></i></span>'
        return f"<code>{c}</code>"
    t = re.sub(r"`([^`]*)`", codigo, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", t)

    def link(m):
        txt, url = m.group(1), m.group(2)
        url = re.sub(r"^paises/([A-Z]{3})\.md$", r"\1.html", url)
        return f'<a href="{url}">{txt}</a>'
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = re.sub(r"(?<![\"'>=])(https?://[^\s<]+)", r'<a href="\1">\1</a>', t)
    return t


def md_para_html(md: str, saltar_titulo=False) -> str:
    out, para, lista, tabela = [], [], None, []

    def fechar():
        nonlocal para, lista, tabela
        if para:
            out.append("<p>" + _inline(" ".join(para)) + "</p>")
            para = []
        if lista is not None:
            out.append("<ul>" + "".join(f"<li>{_inline(x)}</li>" for x in lista) + "</ul>")
            lista = None
        if tabela:
            linhas = [[c.strip() for c in l.strip().strip("|").split("|")] for l in tabela]
            cab, corpo = linhas[0], [l for l in linhas[1:] if not all(set(c) <= set("-: ") for c in l)]
            h = "<div class=\"tabela\"><table><thead><tr>" + "".join(f"<th>{_inline(c)}</th>" for c in cab)
            h += "</tr></thead><tbody>"
            for l in corpo:
                h += "<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in l) + "</tr>"
            out.append(h + "</tbody></table></div>")
            tabela = []

    for linha in md.splitlines():
        s = linha.rstrip()
        if s.startswith("|"):
            if para or lista is not None:
                fechar()
            tabela.append(s)
            continue
        if tabela:
            fechar()
        if not s.strip():
            fechar()
        elif m := re.match(r"^(#{1,4}) (.*)", s):
            fechar()
            nivel = len(m.group(1))
            if nivel == 1 and saltar_titulo:
                continue
            out.append(f"<h{nivel + 1}>{_inline(m.group(2))}</h{nivel + 1}>")
        elif s.startswith("> "):
            fechar()
            out.append(f'<div class="nota">{_inline(s[2:])}</div>')
        elif re.match(r"^\s*([-*]|\d+\.) ", s):
            if para:
                fechar()
            lista = (lista or []) + [re.sub(r"^\s*([-*]|\d+\.) ", "", s)]
        elif lista is not None and s.startswith("  "):
            lista[-1] += " " + s.strip()
        else:
            if lista is not None:
                fechar()
            para.append(s.strip())
    fechar()
    return "\n".join(out)

