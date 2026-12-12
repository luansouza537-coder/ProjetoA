"""Site estático com os resultados (pasta site/, publicada pela Vercel).

    python -m pipeline site            # usa o ano mais recente em resultados/

Não descarrega nada: lê resultados/<ano>/, resultados/backtest/ e docs/, e escreve HTML simples
(sem dependências externas, sem JavaScript de terceiros).
"""
from __future__ import annotations

import csv
import datetime as dt
import html
import json
import pathlib
import re
import shutil

CLASSES = ["Forte", "Moderado", "Intermédio", "Frágil", "Crítico"]
REGIOES = {
    "East Asia & Pacific": "Ásia Oriental e Pacífico",
    "Europe & Central Asia": "Europa e Ásia Central",
    "Latin America & Caribbean": "América Latina e Caraíbas",
    "Middle East, North Africa, Afghanistan & Pakistan": "Médio Oriente, Norte de África, Afeganistão e Paquistão",
    "North America": "América do Norte",
    "South Asia": "Ásia do Sul",
    "Sub-Saharan Africa": "África Subsariana",
}
RENDIMENTO = {"alto": "Alto", "medio_alto": "Médio-alto", "medio_baixo": "Médio-baixo", "baixo": "Baixo"}
AVISO = ("Resultado automático e provisório, calculado com dados públicos do Banco Mundial, do FMI, do UCDP e do "
         "Bank of Canada/Bank of England. Cerca de um terço dos indicadores do método ainda não é automático. "
         "Não é aconselhamento de investimento.")


# ---------------------------------------------------------------- markdown → HTML (o subconjunto usado nos relatórios)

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


# ---------------------------------------------------------------- moldura das páginas

def pagina(titulo: str, corpo: str, raiz: str = "", ativo: str = "") -> str:
    def nav(href, nome, chave):
        cur = ' aria-current="page"' if chave == ativo else ""
        return f'<a href="{raiz}{href}"{cur}>{nome}</a>'
    return f"""<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="Robustez estrutural de 217 países: score, classe, vetos e backtest contra crises.">
<link rel="stylesheet" href="{raiz}estilo.css">
</head>
<body>
<header class="topo"><div class="faixa">
<a class="marca" href="{raiz}index.html">Análise de País</a>
<nav>{nav("index.html", "Ranking", "ranking")}{nav("backtest.html", "Backtest", "backtest")}{nav("metodo.html", "Método", "metodo")}</nav>
</div></header>
<main class="faixa">
{corpo}
</main>
<footer class="faixa rodape"><p>{AVISO}</p></footer>
</body>
</html>
"""


def selo(classe: str) -> str:
    c = classe if classe in CLASSES else None
    if c is None:
        partes = [p for p in classe.split(" / ") if p in CLASSES]
        if partes:
            return " / ".join(selo(p) for p in partes)
        return f'<span class="selo selo-na">{html.escape(classe.replace("Indeterminada — ", "Sem classe: "))}</span>'
    k = CLASSES.index(c)
    return f'<span class="selo selo-{k}"><span class="ponto" aria-hidden="true"></span>{c}</span>'


# ---------------------------------------------------------------- páginas

def _n(x, d=1):
    return "—" if x in (None, "") else f"{float(x):,.{d}f}".replace(",", " ").replace(".", ",")


def ler_resumo(pasta: pathlib.Path, nomes: dict) -> list[dict]:
    with open(pasta / "resumo.csv", encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    for l in linhas:
        l["nome_pt"] = nomes.get(l["iso3"], l["pais"])
        l["regiao_pt"] = REGIOES.get(l["regiao"], l["regiao"])
        l["rend_pt"] = RENDIMENTO.get(l["rendimento"], l["rendimento"])
    return linhas


def pagina_ranking(linhas, ano, versao) -> str:
    ok = sorted([l for l in linhas if l["score"] and "insuficientes" not in l["classe_final"]],
                key=lambda l: -float(l["score"]))
    fora = sorted([l for l in linhas if l not in ok], key=lambda l: l["nome_pt"])
    dist = {c: 0 for c in CLASSES}
    for l in ok:
        dist[l["classe_final"].split(" / ")[-1]] += 1
    dados = [{"i": l["iso3"], "n": l["nome_pt"], "r": l["regiao_pt"], "g": l["rend_pt"],
              "s": float(l["score"]), "c": l["classe_final"], "k": CLASSES.index(l["classe_final"].split(" / ")[-1]),
              "f": float(l["fit_share"]), "v": "; ".join(x for x in (l["vetos_existenciais"], l["vetos_macro"]) if x),
              "a": l["alertas"]} for l in ok]
    linhas_html = []
    for pos, l in enumerate(ok, 1):
        vet = "; ".join(x for x in (l["vetos_existenciais"], l["vetos_macro"]) if x)
        linhas_html.append(
            f'<tr data-i="{l["iso3"]}"><td class="num">{pos}</td>'
            f'<td><a href="paises/{l["iso3"]}.html">{html.escape(l["nome_pt"])}</a></td>'
            f'<td class="num">{_n(l["score"])}</td><td>{selo(l["classe_final"])}</td>'
            f'<td class="num">{_n(l["fit_share"], 0)}%</td>'
            f'<td class="menor">{html.escape(vet) or "—"}</td></tr>')
    total = sum(dist.values())
    barras = "".join(
        f'<div class="dist-item"><div class="dist-rotulo">{selo(c)}</div>'
        f'<div class="dist-barra" title="{c}: {dist[c]} países"><i style="width:{100 * dist[c] / max(dist.values()):.1f}%"></i></div>'
        f'<div class="dist-valor">{dist[c]}</div></div>' for c in CLASSES)
    opc = lambda xs: "".join(f'<option value="{html.escape(x)}">{html.escape(x)}</option>' for x in xs)
    corpo = f"""
<h1>Robustez estrutural dos países — {ano}</h1>
<p class="lead">Score de 0 a 100 e classe de cada país pelo método v{versao}: nove blocos (atividade, preços e finanças,
fiscal, setor externo, social, capacidade do Estado, instituições, demografia, liberdade religiosa) e vetos para
guerra, default, inflação alta, reservas baixas e dívida.</p>
<div class="nota">{AVISO}</div>

<section class="cartoes">
<div class="cartao"><div class="cartao-n">{total}</div><div class="cartao-t">países classificados</div></div>
<div class="cartao"><div class="cartao-n">{len(fora)}</div><div class="cartao-t">sem dados suficientes</div></div>
<div class="cartao"><div class="cartao-n">0,75</div><div class="cartao-t">AUC do score a prever defaults (<a href="backtest.html">backtest</a>)</div></div>
</section>

<h2>Distribuição por classe</h2>
<div class="dist" role="img" aria-label="{'; '.join(f'{c}: {dist[c]}' for c in CLASSES)}">{barras}</div>

<h2>Ranking</h2>
<div class="filtros">
<label>Pesquisar <input id="q" type="search" placeholder="Nome do país" autocomplete="off"></label>
<label>Região <select id="fr"><option value="">Todas</option>{opc(sorted(set(REGIOES.values())))}</select></label>
<label>Classe <select id="fc"><option value="">Todas</option>{opc(CLASSES)}</select></label>
<label>Rendimento <select id="fg"><option value="">Todos</option>{opc(RENDIMENTO.values())}</select></label>
<span id="contagem" class="menor"></span>
</div>
<div class="tabela"><table id="ranking">
<thead><tr><th class="num" data-o="pos">#</th><th data-o="n">País</th><th class="num" data-o="s">Score</th>
<th data-o="k">Classe</th><th class="num" data-o="f">Dados usados</th><th>Vetos</th></tr></thead>
<tbody>{"".join(linhas_html)}</tbody></table></div>
<p class="menor">Clique no cabeçalho para ordenar. «Dados usados» = fit share: a parte do método coberta por dados observados.</p>

<h2>Sem dados suficientes ({len(fora)})</h2>
<p class="menor">{", ".join(f'<a href="paises/{l["iso3"]}.html">{html.escape(l["nome_pt"])}</a>' for l in fora)}</p>

<script>
const D = {json.dumps({d["i"]: d for d in dados}, ensure_ascii=False)};
const tb = document.querySelector("#ranking tbody"), linhas = [...tb.rows];
linhas.forEach((tr, i) => tr.dataset.pos = i + 1);
const norm = s => s.normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();
function filtrar() {{
  const q = norm(document.getElementById("q").value), r = document.getElementById("fr").value,
        c = document.getElementById("fc").value, g = document.getElementById("fg").value;
  let n = 0;
  for (const tr of linhas) {{
    const d = D[tr.dataset.i];
    const ok = (!q || norm(d.n).includes(q) || d.i.toLowerCase() === q) && (!r || d.r === r)
               && (!c || d.c.split(" / ").includes(c)) && (!g || d.g === g);
    tr.hidden = !ok; n += ok;
  }}
  document.getElementById("contagem").textContent = n + " países";
}}
["q", "fr", "fc", "fg"].forEach(id => document.getElementById(id).addEventListener("input", filtrar));
let ordem = {{o: "pos", asc: true}};
document.querySelectorAll("#ranking th[data-o]").forEach(th => th.addEventListener("click", () => {{
  const o = th.dataset.o;
  ordem = {{o, asc: ordem.o === o ? !ordem.asc : (o === "n" || o === "pos" || o === "k")}};
  const v = tr => o === "pos" ? +tr.dataset.pos : D[tr.dataset.i][o];
  linhas.sort((a, b) => {{ const x = v(a), y = v(b);
    return (typeof x === "string" ? x.localeCompare(y, "pt") : x - y) * (ordem.asc ? 1 : -1); }});
  linhas.forEach(tr => tb.appendChild(tr));
  document.querySelectorAll("#ranking th").forEach(t => t.removeAttribute("aria-sort"));
  th.setAttribute("aria-sort", ordem.asc ? "ascending" : "descending");
}}));
filtrar();
</script>
"""
    return pagina(f"Robustez estrutural dos países — {ano}", corpo, ativo="ranking")


def pagina_pais(md: str, linha: dict) -> str:
    titulo = f"{linha['nome_pt']} — análise de país"
    corpo = (f'<p class="menor"><a href="../index.html">← Ranking</a></p>'
             f"<h1>{html.escape(linha['nome_pt'])}</h1>"
             f'<p class="lead">{selo(linha["classe_final"])} &nbsp; Score <strong>{_n(linha["score"])}</strong>/100 · '
             f'{html.escape(linha["regiao_pt"])} · rendimento {linha["rend_pt"].lower()}</p>'
             f'<div class="nota">{AVISO}</div>'
             + md_para_html(md, saltar_titulo=True))
    return pagina(titulo, f'<article class="relatorio">{corpo}</article>', raiz="../")


def _taxas(painel: pathlib.Path, alvo="qualquer"):
    with open(painel, encoding="utf-8") as f:
        ls = [l for l in csv.DictReader(f) if l[alvo] in ("0", "1")]
    out = []
    for c in CLASSES:
        sub = [l for l in ls if l["classe"] == c]
        k = sum(l[alvo] == "1" for l in sub)
        out.append((c, 100 * k / len(sub) if sub else 0, k, len(sub)))
    return out


def grafico_taxas(taxas) -> str:
    """Barras horizontais (uma série): taxa de default ou crise cambial em 3 anos por classe."""
    mx = max(t[1] for t in taxas) or 1
    linhas = "".join(
        f'<div class="dist-item" title="{c}: {_n(p)}% ({k} de {n} país-anos)">'
        f'<div class="dist-rotulo">{selo(c)}</div>'
        f'<div class="dist-barra"><i style="width:{100 * p / mx:.1f}%"></i></div>'
        f'<div class="dist-valor">{_n(p)}%</div></div>' for c, p, k, n in taxas)
    desc = "; ".join(f"{c} {_n(p)}%" for c, p, _, _ in taxas)
    return f'<div class="dist" role="img" aria-label="Taxa de crise por classe: {desc}">{linhas}</div>'


def pagina_backtest(raiz: pathlib.Path) -> str:
    conclusoes = (raiz / "docs" / "backtest_conclusoes.md").read_text(encoding="utf-8")
    conclusoes = conclusoes[conclusoes.find("\n## "):]          # sem o parágrafo com caminhos do repositório
    pasta = raiz / "resultados" / "backtest"
    corpo = ["<h1>O método antecipa crises?</h1>",
             '<p class="lead">Para cada país e ano de 2005 a 2021, o score foi calculado só com os dados até esse ano '
             "e comparado com as crises dos 3 anos seguintes.</p>"]
    p67 = pasta / "v6.7" / "painel.csv"
    if p67.exists():
        corpo += ["<h2>Default ou crise cambial nos 3 anos seguintes, por classe (v6.7)</h2>",
                  grafico_taxas(_taxas(p67)),
                  '<p class="menor">Percentagem de país-anos de cada classe com um default soberano ou uma crise '
                  "cambial nova nos 3 anos seguintes.</p>"]
    corpo.append(md_para_html(conclusoes, saltar_titulo=True))
    rel = [f'<li><a href="backtest/{v.name}.html">Relatório completo — {v.name}</a></li>'
           for v in sorted(pasta.iterdir()) if (v / "backtest.md").exists()] if pasta.exists() else []
    if rel:
        corpo += ["<h2>Relatórios completos</h2>", "<ul>" + "".join(rel) + "</ul>"]
    return pagina("Backtest — o método antecipa crises?", "\n".join(corpo), ativo="backtest")


def pagina_metodo(versao: str) -> str:
    corpo = f"""<h1>Método</h1>
<p class="lead">O Sistema de Análise de País mede a robustez estrutural de um país: a capacidade de atravessar choques
sem crise de dívida, cambial ou institucional.</p>
<ul>
<li><a href="metodo/Sistema_de_Analise_de_Pais_v{versao}.html">Documento do método v{versao} (HTML)</a></li>
<li><a href="metodo/Sistema_de_Analise_de_Pais_v{versao}.pdf">Documento do método v{versao} (PDF)</a></li>
</ul>
<h2>Como ler o resultado</h2>
<ul>
<li><strong>Score (0–100):</strong> média ponderada de nove blocos, cada um feito de indicadores pontuados contra limiares.</li>
<li><strong>Classe:</strong> Forte, Moderado, Intermédio, Frágil ou Crítico, depois de aplicados os vetos.</li>
<li><strong>Vetos:</strong> eventos que baixam a classe seja qual for o score — guerra e default (existenciais),
inflação acima de 25%, reservas abaixo de 2 meses de importações, dívida acima do limiar e a crescer, serviço da
dívida acima de 40% das exportações (macro).</li>
<li><strong>Dados usados (fit share):</strong> a parte do método coberta por dados observados. Projeções,
substituições e indicadores em falta baixam-no.</li>
</ul>
<h2>Fontes</h2>
<ul>
<li>Banco Mundial — World Development Indicators, Worldwide Governance Indicators, Global Financial Development</li>
<li>FMI — World Economic Outlook e Fiscal Monitor</li>
<li>UCDP/PRIO Armed Conflict Dataset (Universidade de Uppsala) — conflitos armados</li>
<li>Bank of Canada / Bank of England Sovereign Default Database — defaults soberanos</li>
<li>Laeven &amp; Valencia (2018), FMI — crises bancárias</li>
</ul>
<p>O código e os dados estão no repositório do projeto; o site é gerado automaticamente a partir dos resultados.</p>
"""
    return pagina("Método", corpo, ativo="metodo")


CSS = """
:root {
  color-scheme: light;
  --fundo: #ffffff; --superficie: #f6f6f4; --texto: #191919; --texto-2: #5c5c5c; --linha: #e4e4e0;
  --acento: #1f6fc9; --barra: #257de0; --nota: #fff8e6; --nota-borda: #e0b84a;
  --c0: #0aac23; --c1: #6b9e2e; --c2: #d99a00; --c3: #f18a59; --c4: #dc3c3d; --cna: #9a9a9a;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --fundo: #141414; --superficie: #1e1e1e; --texto: #efefef; --texto-2: #a3a3a3; --linha: #333333;
    --acento: #6aa9f0; --barra: #338ced; --nota: #2a2416; --nota-borda: #8a6d1f;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --fundo: #141414; --superficie: #1e1e1e; --texto: #efefef; --texto-2: #a3a3a3; --linha: #333333;
  --acento: #6aa9f0; --barra: #338ced; --nota: #2a2416; --nota-borda: #8a6d1f;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--fundo); color: var(--texto);
  font: 16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
a { color: var(--acento); }
.faixa { max-width: 1100px; margin: 0 auto; padding: 0 16px; }
.topo { border-bottom: 1px solid var(--linha); background: var(--fundo); position: sticky; top: 0; z-index: 2; }
.topo .faixa { display: flex; align-items: center; justify-content: space-between; gap: 16px; min-height: 56px; flex-wrap: wrap; }
.marca { font-weight: 700; color: var(--texto); text-decoration: none; }
nav a { margin-left: 18px; color: var(--texto-2); text-decoration: none; }
nav a[aria-current="page"], nav a:hover { color: var(--texto); text-decoration: underline; text-underline-offset: 4px; }
main { padding-top: 8px; padding-bottom: 32px; }
h1 { font-size: 1.9rem; line-height: 1.2; margin: 28px 0 10px; }
h2 { font-size: 1.3rem; margin: 32px 0 10px; }
h3 { font-size: 1.1rem; margin: 24px 0 8px; }
h4, h5 { font-size: 1rem; margin: 20px 0 6px; }
.lead { font-size: 1.08rem; color: var(--texto-2); max-width: 70ch; }
.menor { font-size: .88rem; color: var(--texto-2); }
.nota { background: var(--nota); border-left: 3px solid var(--nota-borda); padding: 10px 14px; margin: 14px 0;
  font-size: .92rem; border-radius: 4px; }
.cartoes { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; margin: 20px 0; }
.cartao { background: var(--superficie); border-radius: 8px; padding: 14px 16px; }
.cartao-n { font-size: 2rem; font-weight: 700; font-variant-numeric: tabular-nums; }
.cartao-t { color: var(--texto-2); font-size: .9rem; }
.dist { display: grid; gap: 8px; max-width: 640px; }
.dist-item { display: grid; grid-template-columns: 130px 1fr 64px; align-items: center; gap: 10px; }
.dist-barra { height: 14px; }
.dist-barra i { display: block; height: 100%; background: var(--barra); border-radius: 0 4px 4px 0; min-width: 2px; }
.dist-valor { font-variant-numeric: tabular-nums; text-align: right; }
.selo { display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; font-size: .92rem; }
.ponto { width: 9px; height: 9px; border-radius: 50%; display: inline-block; background: var(--cna); }
.selo-0 .ponto { background: var(--c0); } .selo-1 .ponto { background: var(--c1); }
.selo-2 .ponto { background: var(--c2); } .selo-3 .ponto { background: var(--c3); }
.selo-4 .ponto { background: var(--c4); } .selo-na { color: var(--texto-2); }
.filtros { display: flex; flex-wrap: wrap; gap: 10px 16px; align-items: end; margin: 8px 0 12px; }
.filtros label { display: flex; flex-direction: column; font-size: .85rem; color: var(--texto-2); gap: 4px; }
.filtros input, .filtros select { font: inherit; color: var(--texto); background: var(--fundo);
  border: 1px solid var(--linha); border-radius: 6px; padding: 6px 8px; min-width: 150px; max-width: 100%; }
.tabela { overflow-x: auto; margin: 10px 0; }
table { border-collapse: collapse; width: 100%; font-size: .92rem; }
th, td { text-align: left; padding: 7px 10px; border-bottom: 1px solid var(--linha); vertical-align: top; }
th { font-weight: 600; color: var(--texto-2); background: var(--fundo); white-space: nowrap; }
th[data-o] { cursor: pointer; }
th[aria-sort="ascending"]::after { content: " ▲"; } th[aria-sort="descending"]::after { content: " ▼"; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
tbody tr:hover { background: var(--superficie); }
.barra { display: inline-block; width: 90px; height: 8px; background: var(--linha); border-radius: 4px; overflow: hidden; vertical-align: middle; }
.barra i { display: block; height: 100%; background: var(--barra); }
code { font-size: .88em; background: var(--superficie); padding: 1px 4px; border-radius: 4px; }
.relatorio p, .relatorio li { max-width: 80ch; }
.rodape { border-top: 1px solid var(--linha); color: var(--texto-2); font-size: .85rem; padding-top: 12px; padding-bottom: 24px; }
@media (max-width: 600px) {
  h1 { font-size: 1.5rem; }
  nav a { margin-left: 0; margin-right: 14px; }
  .dist-item { grid-template-columns: 110px 1fr 54px; }
  .filtros label, .filtros input, .filtros select { width: 100%; }
}
"""


def gerar(raiz: pathlib.Path, ano: int | None = None) -> pathlib.Path:
    res = raiz / "resultados"
    anos = sorted(int(p.name) for p in res.iterdir() if p.is_dir() and p.name.isdigit() and (p / "resumo.csv").exists())
    ano = ano or anos[-1]
    pasta = res / str(ano)
    with open(raiz / "dados" / "nomes_pt.csv", encoding="utf-8") as f:
        nomes = {r["iso3"]: r["nome"] for r in csv.DictReader(f)}
    linhas = ler_resumo(pasta, nomes)
    primeiro = (pasta / "paises" / f"{linhas[0]['iso3']}.md").read_text(encoding="utf-8")
    versao = re.search(r"método v([\w.\-]+)\)", primeiro).group(1)

    saida = raiz / "site"
    if saida.exists():
        shutil.rmtree(saida)
    (saida / "paises").mkdir(parents=True)
    (saida / "backtest").mkdir()
    (saida / "metodo").mkdir()
    (saida / "estilo.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (saida / "index.html").write_text(pagina_ranking(linhas, ano, versao), encoding="utf-8")
    for l in linhas:
        md = (pasta / "paises" / f"{l['iso3']}.md").read_text(encoding="utf-8")
        (saida / "paises" / f"{l['iso3']}.html").write_text(pagina_pais(md, l), encoding="utf-8")
    (saida / "backtest.html").write_text(pagina_backtest(raiz), encoding="utf-8")
    bt = res / "backtest"
    if bt.exists():
        for v in sorted(bt.iterdir()):
            if (v / "backtest.md").exists():
                corpo = (f'<p class="menor"><a href="../backtest.html">← Backtest</a></p>'
                         + md_para_html((v / "backtest.md").read_text(encoding="utf-8")))
                (saida / "backtest" / f"{v.name}.html").write_text(
                    pagina(f"Backtest {v.name}", f'<article class="relatorio">{corpo}</article>', raiz="../"),
                    encoding="utf-8")
    (saida / "metodo.html").write_text(pagina_metodo(versao), encoding="utf-8")
    for f in (raiz / "docs").glob(f"Sistema_de_Analise_de_Pais_v{versao}.*"):
        if f.suffix in (".html", ".pdf"):
            shutil.copy(f, saida / "metodo" / f.name)
    if (raiz / "docs" / "estilo.css").exists():
        shutil.copy(raiz / "docs" / "estilo.css", saida / "metodo" / "estilo.css")
    (saida / "gerado.txt").write_text(f"ano {ano} · método v{versao} · gerado em {dt.date.today().isoformat()}\n",
                                      encoding="utf-8")
    return saida
