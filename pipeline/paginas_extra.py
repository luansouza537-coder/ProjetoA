"""Páginas extra do site: “O que mudou”, fila de revisão (interna) e arquivos CSV para baixar.

Usado por pipeline/site.py → gerar(). As funções de comparação não dependem do HTML e são testadas à parte.
"""
from __future__ import annotations

import csv
import html
import pathlib

from .site import AREAS, CLASSES, INDIC, NOME_SITE, _f, _n, _nota, classe_base, classe_da_nota, pagina, selo

LIMIAR_NOTA = 3.0      # variação da nota (pontos) que conta como mudança mesmo sem mudar de classe
LIMIAR_AREA = 3.0      # variação de uma área que se mostra como razão
CORTES = {"Forte": 75, "Moderado": 55, "Intermediário": 40, "Frágil": 25}     # nota mínima de cada classe
VETO_CURTO = {
    "divida": "dívida pública alta e subindo", "inflacao": "inflação muito alta", "reservas": "reservas muito baixas",
    "emp": "moeda sob forte pressão", "servico_divida": "pagamento da dívida externa acima de 40% das exportações",
    "conflito": "guerra", "default": "deixou de pagar a dívida",
}


def rotulos_vetos(cfg: dict) -> dict[str, str]:
    """Nome técnico do veto (como fica no resumo) → texto curto para o site."""
    return {cv["nome"]: VETO_CURTO.get(vid, cv["nome"]) for vid, cv in (cfg.get("vetos") or {}).items()}


# ---------------------------------------------------------------- comparação

def ler_resumo(f: pathlib.Path) -> dict[str, dict]:
    if not f.exists():
        return {}
    with open(f, encoding="utf-8") as fh:
        return {r["iso3"]: r for r in csv.DictReader(fh)}


def _classe(r: dict | None) -> str | None:
    if not r or not r.get("score") or "insuficientes" in r.get("classe_final", ""):
        return None
    return classe_base(r["classe_final"])


def _vetos(r: dict) -> set[str]:
    return {v for k in ("vetos_existenciais", "vetos_macro") for v in (r.get(k) or "").split("; ") if v}


def mudancas(antes: dict[str, dict], depois: dict[str, dict], rotulos: dict | None = None) -> list[dict]:
    """Países que mudaram de classe ou cuja nota variou pelo menos LIMIAR_NOTA, com as razões visíveis no resumo."""
    out = []
    for iso, d in depois.items():
        a = antes.get(iso)
        if a is None:
            continue
        ca, cd = _classe(a), _classe(d)
        sa, sd = (_f(a["score"]) if ca else None), (_f(d["score"]) if cd else None)
        delta = None if sa is None or sd is None else sd - sa
        if ca == cd and (delta is None or abs(delta) < LIMIAR_NOTA):
            continue
        razoes = []
        if ca is None and cd is not None:
            razoes.append("passou a ter dados suficientes para uma nota")
        elif ca is not None and cd is None:
            razoes.append("deixou de ter dados suficientes para uma nota")
        rot = rotulos or {}
        sentido = _sentido(ca, cd, delta)
        novos = sorted(rot.get(v, v) for v in _vetos(d) - _vetos(a))
        saiu = sorted(rot.get(v, v) for v in _vetos(a) - _vetos(d))
        # Só as razões que vão no sentido da mudança: perder um alerta não explica uma queda (e vice-versa),
        # salvo quando um alerta foi trocado por outro.
        if novos and (sentido != 1 or saiu):
            razoes.append("novo alerta grave: " + ", ".join(novos))
        if saiu and (sentido != -1 or novos):
            razoes.append("deixou de ter o alerta grave: " + ", ".join(saiu))
        explica = (novos and sentido == -1) or (saiu and sentido == 1)
        if ca and cd and ca != cd and sa is not None and sd is not None and not explica:
            # Os limites contam sobre a classe que a nota daria sozinha (antes dos alertas graves).
            ba, bd = classe_da_nota(sa), classe_da_nota(sd)
            if sentido == -1 and CORTES.get(ba) is not None and sd < CORTES[ba] <= sa:
                razoes.append(f"a nota desceu abaixo de {CORTES[ba]}, o limite de {ba}")
            elif sentido == 1 and CORTES.get(bd) is not None and sa < CORTES[bd] <= sd:
                razoes.append(f"a nota chegou a {CORTES[bd]}, o limite de {bd}")
            mantidos = sorted(rot.get(v, v) for v in _vetos(a) & _vetos(d))
            if mantidos and cd != bd:
                razoes.append(("mantém o alerta grave “" if len(mantidos) == 1 else "mantém os alertas graves “")
                              + "”, “".join(mantidos) + "”, que baixa a classe")
        areas = []
        for b in AREAS:
            xa, xd = _f(a.get(f"bloco_{b}")), _f(d.get(f"bloco_{b}"))
            if xa is not None and xd is not None and abs(xd - xa) >= 0.5:
                casas = 0 if abs(xd - xa) >= LIMIAR_AREA else 1
                areas.append((abs(xd - xa), f"{AREAS[b][0]} {'+' if xd > xa else '−'}{_n(abs(xd - xa), casas)}"))
        areas.sort(reverse=True)
        razoes += [t for v, t in areas[:3] if v >= LIMIAR_AREA]
        if not razoes and ca and cd and ca != cd and delta is not None and abs(delta) < 1:
            # mudança pequena que atravessou o limite da classe: mostrar a área que mais mexeu
            razoes.append("estava no limite da classe (a nota mudou menos de 0,1)" if abs(delta) < 0.05 else
                          f"estava perto do limite da classe (nota {'+' if delta > 0 else '−'}{_n(abs(delta), 1)})")
            razoes += [t for _, t in areas[:1]]
        out.append({"iso3": iso, "classe_antes": ca, "classe_depois": cd, "nota_antes": sa, "nota_depois": sd,
                    "delta": delta, "razoes": razoes, "sentido": sentido})
    return sorted(out, key=lambda m: (m["classe_antes"] == m["classe_depois"], -abs(m["delta"] or 100)))


def _sentido(ca, cd, delta) -> int:
    """+1 melhorou, −1 piorou, 0 indefinido (entrou ou saiu da lista com nota)."""
    if ca and cd and ca != cd:
        return 1 if CLASSES.index(cd) < CLASSES.index(ca) else -1
    if delta is not None:
        return 1 if delta > 0 else -1
    return 0


def mudancas_ano(historico: pathlib.Path, ano: int, rotulos: dict | None = None) -> list[dict]:
    """Mudanças de ano-1 para ano em resultados/historico.csv (mesmo método nos dois anos)."""
    antes, depois = {}, {}
    if not historico.exists():
        return []
    with open(historico, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            linha = {"iso3": r["iso3"], "score": r["score"],
                     "classe_final": r["classe"] if r["score"] else "Indeterminada — dados insuficientes",
                     "vetos_macro": r.get("vetos", ""), **{k: v for k, v in r.items() if k.startswith("bloco_")}}
            if int(r["ano"]) == ano - 1:
                antes[r["iso3"]] = linha
            elif int(r["ano"]) == ano:
                depois[r["iso3"]] = linha
    return mudancas(antes, depois, rotulos)


# ---------------------------------------------------------------- página “O que mudou”

def tipo_mudanca(m: dict, contexto: str) -> str:
    """Natureza da mudança, para não confundir uma revisão de dados com uma mudança real no país.
    contexto: "atualizacao" (mesmo ano de dados, publicação anterior) ou "ano" (ano anterior, mesmo método)."""
    razoes = m.get("razoes") or []
    if any("ter dados suficientes" in r for r in razoes):
        return "Dados disponíveis"
    eventos = (VETO_CURTO["conflito"], VETO_CURTO["default"])
    if any(r.startswith(("novo alerta grave", "deixou de ter o alerta grave")) and any(e in r for e in eventos)
           for r in razoes):
        return "Evento (guerra ou calote)"
    return "Revisão de dados ou do método" if contexto == "atualizacao" else "Mudança nos dados do país"


def _tabela_mudancas(ms, nomes, prefixo="paises/", contexto="ano") -> str:
    if not ms:
        return "<p>Nenhum país mudou de classe nem teve uma variação da nota de 3 pontos ou mais.</p>"
    linhas = []
    for m in ms:
        seta = {1: "▲", -1: "▼", 0: "•"}[m["sentido"]]
        cls = {1: "sobe", -1: "desce", 0: ""}[m["sentido"]]
        classe = (f'{selo(m["classe_antes"] or "")} → {selo(m["classe_depois"] or "")}'
                  if m["classe_antes"] != m["classe_depois"] else selo(m["classe_depois"] or ""))
        casas = 1 if m["delta"] is not None and abs(m["delta"]) < 2 else 0   # 55,6 → 54,6, não “56 → 55”
        fmt = (lambda x: _n(x, 1)) if casas else _nota      # sem decimais, mas nunca arredondado para outro limite
        nota = (f'{fmt(m["nota_antes"])} → {fmt(m["nota_depois"])}'
                if m["nota_antes"] is not None and m["nota_depois"] is not None
                else _nota(m["nota_depois"] if m["nota_depois"] is not None else m["nota_antes"]))
        razoes = "; ".join(html.escape(r) for r in m["razoes"]) or "—"
        linhas.append(f'<tr><th scope="row"><span class="{cls}" aria-hidden="true">{seta}</span> '
                      f'<a href="{prefixo}{m["iso3"]}.html">{html.escape(nomes.get(m["iso3"], m["iso3"]))}</a></th>'
                      f'<td>{classe}</td><td class="num">{nota}</td>'
                      f'<td class="menor">{tipo_mudanca(m, contexto)}</td><td class="menor">{razoes}</td></tr>')
    return ('<div class="tabela"><table class="cmp mudancas"><thead><tr><th>País</th><th>Classe</th>'
            '<th class="num">Nota</th><th>Tipo</th><th>Motivo</th></tr></thead><tbody>' + "".join(linhas) + "</tbody></table></div>")


def _data_pt(d) -> str:
    a, m, dia = (str(d or "?-?-?").split("-") + ["?", "?"])[:3]
    return f"{dia}/{m}/{a}"


def pagina_mudou(ms_atual, meta_anterior, ms_ano, ano, nomes) -> str:
    def resumo(ms):
        sobe = sum(1 for m in ms if m["classe_antes"] and m["classe_depois"] and m["sentido"] > 0
                   and m["classe_antes"] != m["classe_depois"])
        desce = sum(1 for m in ms if m["classe_antes"] and m["classe_depois"] and m["sentido"] < 0
                    and m["classe_antes"] != m["classe_depois"])
        return (f"{sobe} {'subiu' if sobe == 1 else 'subiram'} de classe · "
                f"{desce} {'desceu' if desce == 1 else 'desceram'}")
    if meta_anterior:
        bloco_atual = (f'<h2>Desde a atualização anterior</h2><p class="menor">Comparação com os resultados publicados '
                       f'em {_data_pt(meta_anterior.get("data"))} (método v{html.escape(str(meta_anterior.get("versao", "?")))}), '
                       f'para o mesmo ano de dados ({ano}). Mudam porque as fontes revisaram dados, porque saíram dados novos '
                       f'ou porque o método foi revisado; salvo os eventos, não são mudanças no país. {resumo(ms_atual)}.</p>'
                       + _tabela_mudancas(ms_atual, nomes, contexto="atualizacao"))
    else:
        bloco_atual = "<h2>Desde a atualização anterior</h2><p>Ainda não há uma atualização anterior para comparar.</p>"
    bloco_ano = (f'<h2>De {ano - 1} para {ano}</h2><p class="menor">Nota calculada com o mesmo método para os dois anos, '
                 f'com os dados disponíveis em cada um. {resumo(ms_ano)}.</p>' + _tabela_mudancas(ms_ano, nomes, contexto="ano"))
    corpo = (f'<section class="faixa secao"><h1>O que mudou</h1><p class="lead">Os países que mudaram de classe ou cuja '
             f'nota variou {_n(LIMIAR_NOTA, 0)} pontos ou mais. ▲ melhorou · ▼ piorou.</p>'
             '<p class="menor">A coluna “Tipo” separa o que mudou no país do que mudou na forma de medir: '
             '<strong>Mudança nos dados do país</strong> (os números do país mudaram de um ano para o outro), '
             '<strong>Evento</strong> (começou ou terminou uma guerra ou um calote), <strong>Revisão de dados ou do '
             'método</strong> (o mesmo ano, recalculado) e <strong>Dados disponíveis</strong> (passou a ter, ou deixou '
             f'de ter, dados para uma nota).</p>{bloco_atual}{bloco_ano}</section>')
    return pagina(f"O que mudou — {NOME_SITE}", corpo, ativo="mudou",
                  descricao="Que países mudaram de classe desde a última atualização e de um ano para o outro, e por quê.")


# ---------------------------------------------------------------- fila de revisão (página interna)

FONTE_EVENTO = {
    "default": ("BoC–BoE (Bank of Canada / Bank of England)", "https://www.bankofcanada.ca/?s=sovereign+default+database"),
    "conflito": ("UCDP (Uppsala)", "https://ucdp.uu.se/"),
}


def pagina_revisao(filas: list[tuple[int, list[dict], list[str]]], nomes) -> str:
    """filas: [(ano, eventos por confirmar, avisos de fontes desatualizadas)]."""
    partes = []
    for ano, confirmar, avisos in filas:
        partes.append(f"<h2>Ano avaliado {ano} — {len(confirmar)} por confirmar</h2>")
        if avisos:
            partes.append('<div class="avisos"><ul>' + "".join(f"<li>{html.escape(a)}</li>" for a in avisos)
                          + "</ul></div>")
        if not confirmar:
            partes.append("<p>Nada por confirmar.</p>")
            continue
        linhas, yaml_txt = [], []
        for c in confirmar:
            fonte, url = FONTE_EVENTO[c["indicador"]]
            linhas.append(f'<tr><th scope="row"><a href="paises/{c["pais"]}.html">'
                          f'{html.escape(nomes.get(c["pais"], c["pais"]))}</a> ({c["pais"]})</th>'
                          f'<td>{c["indicador"]}</td><td><code>{html.escape(str(c.get("valor") or "por decidir"))}</code></td>'
                          f'<td class="menor">{html.escape(c["detalhe"])}</td>'
                          f'<td class="menor"><a href="{url}" rel="noopener">{fonte}</a></td></tr>')
            nota = "nota_default" if c["indicador"] == "default" else "nota_conflito"
            yaml_txt.append(f'{c["pais"]}:\n  {ano}: {{{c["indicador"]}: {c.get("valor") or "atrasados | nenhum"}, '
                            f'{nota}: "confirmado: …"}}')
        partes.append('<div class="tabela"><table class="cmp"><thead><tr><th>País</th><th>Evento</th><th>Valor atual</th>'
                      '<th>De onde vem</th><th>Verificar em</th></tr></thead><tbody>' + "".join(linhas)
                      + "</tbody></table></div>")
        partes.append('<details class="tecnico"><summary>Modelo para copiar para dados/eventos.yaml</summary>'
                      f'<pre><code>{html.escape(chr(10).join(yaml_txt))}</code></pre></details>')
    corpo = ('<section class="faixa secao"><h1>Fila de revisão</h1><p class="lead">Página de trabalho do analista. '
             "Eventos que o sistema herdou da última edição da fonte e que ainda não foram confirmados à mão, e atrasos "
             "a credores oficiais que a regra automática não trata como calote (“por decidir”). "
             "Para cada um: verificar na fonte, declarar em <code>dados/eventos.yaml</code> com uma nota “confirmado:” "
             "ou “revisto:”, e rodar o pipeline de novo.</p>"
             '<p class="menor">As anomalias nos dados (valores impossíveis, quebras de série, fontes contraditórias) '
             "estão no relatório <code>resultados/&lt;ano&gt;/validacao.md</code>; quando aparecem, a atualização "
             "para e abre uma issue no GitHub.</p>" + "".join(partes) + "</section>")
    h = pagina(f"Fila de revisão — {NOME_SITE}", corpo)
    return h.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)


# ---------------------------------------------------------------- arquivos CSV para baixar

TIPO_TXT = {"observado": "medido", "projecao": "projeção", "triangulado": "triangulado",
            "substituicao": "substituto (indicador parecido)", "metodo": "calculado pelo método"}


def _escrever(f: pathlib.Path, cab: list[str], linhas: list[list]):
    f.parent.mkdir(parents=True, exist_ok=True)
    with open(f, "w", newline="", encoding="utf-8-sig") as fh:      # BOM: o Excel lê bem os acentos
        w = csv.writer(fh)
        w.writerow(cab)
        w.writerows(linhas)


def escrever_csvs(saida: pathlib.Path, linhas, hist, entradas: dict, margens: dict, ano: int) -> dict[str, str]:
    """Escreve site/dados/*.csv e devolve {nome: caminho relativo} para os links."""
    pasta = saida / "dados"
    nomes = {l["iso3"]: l["nome_pt"] for l in linhas}
    cab = (["iso3", "pais", "regiao", "rendimento", "posicao", "nota", "nota_min_provavel", "nota_max_provavel",
            "classe", "dados_disponiveis_pct", "alertas_graves", "risco_bancario", "risco_bancario_nivel", "rumo_10_anos",
            "tendencia_pontos_por_decada"] + [AREAS[b][0] for b in AREAS])
    tab = []
    for l in sorted(linhas, key=lambda l: (not l["classificado"], -(float(l["score"]) if l["classificado"] else 0))):
        mg = margens.get(l["iso3"]) or (None, None)
        tab.append([l["iso3"], l["nome_pt"], l["regiao_pt"], l["rend_pt"], l.get("pos", ""),
                    l["score"] if l["classificado"] else "", _r(mg[0]), _r(mg[1]),
                    l["classe_final"] if l["classificado"] else "Sem nota (dados insuficientes)", l["fit_share"],
                    "; ".join(x for x in (l["vetos_existenciais"], l["vetos_macro"]) if x),
                    (l.get("rb") or {}).get("indice", ""), (l.get("rb") or {}).get("nivel", ""),
                    (l["rumo"][0] + (f", mas {l['rumo'][5]}" if l["rumo"][5] else "")) if l.get("rumo") else "", _r(l["rumo"][1]) if l.get("rumo") else ""]
                   + [l[f"bloco_{b}"] for b in AREAS])
    _escrever(pasta / f"paises_{ano}.csv", cab, tab)
    _escrever(pasta / "historico.csv", ["iso3", "pais", "ano", "nota", "classe"],
              [[iso, nomes.get(iso, iso), a, "" if s is None else s, c] for iso in sorted(hist)
               for a, s, c in sorted(hist[iso])])
    cab_ind = ["iso3", "pais", "indicador", "descricao", "valor", "ano_do_dado", "tipo", "fonte", "nota"]
    todos = []
    for iso in sorted(entradas):
        ls = []
        for k, d in (entradas[iso].get("dados") or {}).items():
            if not isinstance(d, dict) or d.get("valor") is None:
                continue
            ls.append([iso, nomes.get(iso, iso), k, INDIC.get(k, (k,))[0], d["valor"], d.get("ano", ""),
                       TIPO_TXT.get(d.get("tipo", ""), d.get("tipo", "")), d.get("fonte", ""), d.get("nota", "") or d.get("correcao", "")])
        from .site import _fontes_outros
        meta = _fontes_outros()
        for k, o in (entradas[iso].get("outros") or {}).items():
            ls.append([iso, nomes.get(iso, iso), k, f'{meta.get(k, {}).get("nome", k)} ({meta.get(k, {}).get("unidade", "")})',
                       o["valor"], o["ano"], "contexto (não entra na nota)", o.get("fonte", ""), ""])
        _escrever(pasta / "paises" / f"{iso}.csv", cab_ind, ls)
        todos += ls
    _escrever(pasta / f"indicadores_{ano}.csv", cab_ind, todos)
    return {"paises": f"dados/paises_{ano}.csv", "historico": "dados/historico.csv",
            "indicadores": f"dados/indicadores_{ano}.csv"}


def _r(x):
    return "" if x is None else round(x, 1)


def secao_descargas(links: dict, ano: int, prefixo: str = "") -> str:
    return (f'<h2 id="descargas">Baixar os dados</h2><p class="menor">Arquivos CSV (abrem no Excel ou no Google '
            f'Sheets). Pode usá-los livremente, citando o {NOME_SITE} e as fontes originais.</p><ul>'
            f'<li><a href="{prefixo}{links["paises"]}" download>Notas e classes de todos os países em {ano}</a> — '
            "com a nota de cada área e a margem provável da nota</li>"
            f'<li><a href="{prefixo}{links["indicadores"]}" download>Todos os indicadores de todos os países</a> — '
            "valor, ano do dado, tipo e fonte</li>"
            f'<li><a href="{prefixo}{links["historico"]}" download>Evolução da nota desde 2005</a></li></ul>')

