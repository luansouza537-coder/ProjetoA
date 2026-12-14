"""Documento técnico do método, gerado a partir da configuração em uso.

Tudo o que aqui aparece (indicadores, pesos, escalas, fontes, alertas, limites) é lido da configuração e de
pipeline/fontes.yaml no momento em que o site é gerado — o documento não pode ficar atrasado em relação ao método.
"""
from __future__ import annotations

import html
import pathlib
import re

import yaml

from .site import AREAS, INDIC, NOME_SITE, VETO_TXT, _n, md_para_html, pagina

REPO = "https://github.com/luansouza537-coder/ProjetoA"
NOMES_FONTE = {"wb": "Banco Mundial (WDI)", "imf": "FMI", "wgi": "Banco Mundial (WGI)", "owid": "Our World in Data",
               "ilo": "OIT (ILOSTAT)"}
GRUPOS_DIVIDA = {"avancada": "avançadas", "emergente": "emergentes", "fronteira": "fronteira",
                 "fx": "dívida sobretudo externa", "uniao_monetaria": "uniões monetárias africanas"}
JANELA_TXT = {"macro": "dados macroeconômicos", "indice_anual": "índices anuais", "inquerito": "pesquisas",
              "periodico": "avaliações periódicas"}
TIPO_TXT = {"metodo": "calculado pelo método", "substituicao": "substituto (indicador parecido)"}


def _x(v) -> str:
    """Número sem zeros a mais, com vírgula decimal."""
    if isinstance(v, (int, float)):
        return f"{v:g}".replace(".", ",")
    return html.escape(str(v))


def escala_txt(esc: dict) -> str:
    """Como o valor do indicador vira uma nota de 0 a 100, em palavras."""
    t = esc["tipo"]
    if t == "banda":
        v, r = float(esc["verde"]), float(esc["vermelho"])
        meio = f"; {_x(esc['mid'])} → 50" if "mid" in esc else ""
        if v < r:
            return f"≤ {_x(v)} → 100; ≥ {_x(r)} → 0{meio}"
        return f"≥ {_x(v)} → 100; ≤ {_x(r)} → 0{meio}"
    if t == "u":
        (vl, vh), (rl, rh) = esc["verde"], esc["vermelho"]
        return f"entre {_x(vl)} e {_x(vh)} → 100; ≤ {_x(rl)} ou ≥ {_x(rh)} → 0"
    if t == "log":
        return f"escala logarítmica: {_x(esc['min'])} → 0; {_x(esc['max'])} → 100"
    if t == "categorico":
        return "; ".join(f"{html.escape(str(k)).replace('_', ' ')} → {_x(v)}" for k, v in esc["mapa"].items())
    if t == "por_grupo":
        return "por grupo de países: " + "; ".join(
            f"{GRUPOS_DIVIDA.get(g, g)} ≤ {_x(s['verde'])} → 100, ≥ {_x(s['vermelho'])} → 0" for g, s in esc["grupos"].items())
    return html.escape(str(esc))


def _serie_txt(s: dict) -> str:
    if "series" in s:
        return " + ".join(_serie_txt(x) for x in s["series"].values())
    nome = s.get("nome_fonte") or NOMES_FONTE.get(s.get("fonte"), s.get("fonte", ""))
    return f"{html.escape(nome)} <code>{html.escape(str(s.get('codigo', '')))}</code>"


def fonte_txt(fid: str, fontes: dict, alternativas: list, equivalentes: list = ()) -> str:
    spec = (fontes.get("indicadores") or {}).get(fid)
    if not spec:
        return '<span class="menor">ainda sem fonte automática — fica ausente em todos os países</span>'
    if "derivado" in spec:
        partes = " + ".join(_serie_txt(s) for s in spec["series"].values())
        txt = f"calculado a partir de {partes}"
    else:
        txt = _serie_txt(spec)
    if spec.get("tipo") in TIPO_TXT:
        rot = TIPO_TXT[spec["tipo"]]
        if spec["tipo"] == "substituicao":
            rot = ("substituto equivalente (mede o mesmo; não baixa a cobertura)" if fid in equivalentes
                   else "substituto aproximado (mede algo parecido; conta como dado menos confiável)")
        txt += f'<br><span class="menor">{rot}'
        txt += f": {html.escape(spec['nota'])}</span>" if spec.get("nota") else "</span>"
    if "alternativa" in spec and fid in alternativas:
        txt += f'<br><span class="menor">recurso onde falta: {_serie_txt(spec["alternativa"])}</span>'
    return txt


def _nome(fid: str, tecnico: str) -> str:
    if fid in INDIC:
        return f"{html.escape(INDIC[fid][0])}<br><span class=\"menor\"><code>{fid}</code></span>"
    return f"{html.escape(tecnico)}<br><span class=\"menor\"><code>{fid}</code></span>"


def cobertura_maxima(cfg: dict, fontes: dict) -> float:
    """Cobertura máxima possível (%): o peso total dos indicadores que têm fonte automática."""
    tem = falta = 0.0
    for bl in cfg["blocos"].values():
        for lid, ln in bl["indicadores"].items():
            for fid, f in (ln["sub"] if "sub" in ln else {lid: {**ln, "peso": 100}}).items():
                w = bl["peso"] * ln["peso"] * f["peso"] / 1e4
                if fid in (fontes.get("indicadores") or {}):
                    tem += w
                else:
                    falta += w
    return 100 * tem / (tem + falta)


def tabela_indicadores(cfg: dict, fontes: dict) -> str:
    alternativas = cfg.get("usar_alternativas") or []
    equivalentes = cfg.get("substitutos_equivalentes") or []
    janelas = cfg["janelas"]
    blocos = []
    total = 0
    for bid, bl in cfg["blocos"].items():
        linhas = []
        for lid, ln in bl["indicadores"].items():
            folhas = ln["sub"] if "sub" in ln else {lid: {**ln, "peso": 100}}
            if "sub" in ln:
                linhas.append(f'<tr class="linha-grupo"><th colspan="5">{html.escape(ln["nome"])} — '
                              f'{_x(ln["peso"])}% da área</th></tr>')
            for fid, f in folhas.items():
                total += 1
                p_area = ln["peso"] * f["peso"] / 100
                p_total = bl["peso"] * p_area / 100
                jan = f.get("janela", "macro")
                linhas.append(
                    f'<tr><td>{_nome(fid, f["nome"])}</td>'
                    f'<td class="num">{_x(round(p_area, 2))}%<br><span class="menor">{_x(round(p_total, 2))}% do total</span></td>'
                    f'<td>{escala_txt(f["escala"])}</td>'
                    f'<td class="num">{janelas.get(jan, "?")} anos<br><span class="menor">{JANELA_TXT.get(jan, jan)}</span></td>'
                    f'<td>{fonte_txt(fid, fontes, alternativas, equivalentes)}</td></tr>')
        nome = AREAS.get(bid, (bl["nome"],))[0]
        blocos.append(
            f'<h3 id="area-{bid}">{html.escape(nome)} — {_x(bl["peso"])}% da nota</h3>'
            f'<div class="tabela"><table class="tecnico-tab"><thead><tr><th>Indicador</th><th class="num">Peso</th>'
            f'<th>Valor → nota (0 a 100)</th><th class="num">Idade máxima</th><th>Fonte</th></tr></thead>'
            f'<tbody>{"".join(linhas)}</tbody></table></div>')
    sem_fonte = sum(1 for bl in cfg["blocos"].values() for lid, ln in bl["indicadores"].items()
                    for fid in (ln["sub"] if "sub" in ln else {lid: ln}) if fid not in (fontes.get("indicadores") or {}))
    return total, sem_fonte, "".join(blocos)


def alertas_txt(cfg: dict) -> str:
    itens = []
    for vid, v in (cfg.get("vetos") or {}).items():
        if v.get("categoria") == "alerta":
            continue
        txt = VETO_TXT.get(vid, v["nome"])
        if vid == "divida":
            txt += f" “A subir”: mais de {_x(v.get('crescente_pp', 3))} pontos do PIB em 5 anos."
        itens.append(f'<tr><td>{html.escape(txt)}</td><td class="menor"><code>{vid}</code> · {html.escape(v["nome"])}'
                     f' · {"existencial" if v["categoria"] == "existencial" else "macro"}</td></tr>')
    return ('<div class="tabela"><table><thead><tr><th>Alerta grave</th><th>Regra técnica</th></tr></thead><tbody>'
            + "".join(itens) + "</tbody></table></div>")


def limites_txt(cfg: dict) -> str:
    itens = []
    for t in cfg.get("teto_instituicoes") or []:
        if t.get("ativo"):
            itens.append(f"<li>Área “{AREAS[t['bloco']][0]}” abaixo de {_x(t['limiar'])} → no máximo "
                         f"<strong>{t['teto']}</strong> ({html.escape(t.get('motivo', ''))}).</li>")
    for t in cfg.get("teto_dados") or []:
        itens.append(f"<li>Dados para menos de {_x(t['fit_share_min'])}% do que o método avalia → no máximo "
                     f"<strong>{t['teto']}</strong>.</li>")
    tb = cfg.get("teto_bloco_critico") or {}
    if tb.get("ativo"):
        itens.append(f"<li>Uma área econômica ({', '.join(tb['blocos'])}) abaixo de {_x(tb['limiar'])} → no máximo "
                     f"{tb['um_bloco']}; duas → {tb['dois_blocos']}.</li>")
    return "<ul>" + "".join(itens) + "</ul>"


def dados_em_falta_txt(cfg: dict) -> str:
    pen = cfg["fit_share"]["penalizacao"]
    cm = cfg["cobertura_minima"]
    imp = cfg.get("imputacao") or {}
    enc = cfg.get("encolher_blocos") or {}
    jan = ", ".join(f"{JANELA_TXT.get(k, k)} {v} anos" for k, v in cfg["janelas"].items())
    itens = [
        f"<li><strong>Idade máxima dos dados:</strong> {jan}. Mais antigos ficam de fora.</li>",
        "<li><strong>Indicador ausente:</strong> não conta como zero; a área faz a média só com os que existem "
        "(os pesos são redistribuídos dentro da linha e da área).</li>",
        f"<li><strong>Cobertura dos dados</strong> (a porcentagem mostrada em cada ficha): cada indicador vale o seu peso "
        f"total; é descontado: {', '.join(f'{TIPO_TXT.get(k, k)} {_x(v * 100)}%' for k, v in pen.items() if v)} do peso "
        "de cada valor desse tipo.</li>",
        f"<li><strong>Nota exige</strong> pelo menos {cm['blocos']} áreas com {_x(cm['cobertura_bloco'] * 100)}% dos "
        f"dados, uma delas econômica ({', '.join(cm.get('pelo_menos_um_macro') or [])}).</li>",
    ]
    if enc.get("ativo"):
        itens.append(f"<li><strong>Área com poucos dados</strong> (menos de {_x(enc['cobertura'] * 100)}%): a nota da área "
                     f"é puxada para {_x(enc['alvo'])} em proporção ao que falta, só para baixo.</li>")
    if imp.get("ativo"):
        itens.append(f"<li><strong>Estimativa prudente</strong> para {len(imp['indicadores'])} indicadores-chave quando o "
                     f"país não os publica: o percentil {imp['percentil']} (o “quarto pior”) dos países da mesma região e "
                     f"renda, com pelo menos {imp['minimo_dadores']} países. Indicadores: "
                     + ", ".join(f"<code>{i}</code>" for i in imp["indicadores"]) + ".</li>")
    tr = cfg["trajetoria"]
    itens.append(f"<li><strong>Tendência:</strong> se os indicadores de uma área melhoraram em média mais de "
                 f"{_x(tr['limiar_pontos'])} pontos em 5 anos, a área é multiplicada por {_x(tr['melhorar'])}; se pioraram, "
                 f"por {_x(tr['deteriorar'])}.</li>")
    return "<ul>" + "".join(itens) + "</ul>"


def perfis_txt(cfg: dict) -> str:
    linhas = []
    for pid, p in (cfg.get("perfis") or {}).items():
        na = ", ".join(f"<code>{x}</code>" for x in p.get("nao_aplicavel") or []) or "—"
        linhas.append(f"<tr><td>{pid}</td><td>{html.escape(p['nome'])}</td><td>{na}</td></tr>")
    return ('<div class="tabela"><table><thead><tr><th>Perfil</th><th>Países</th><th>Indicadores que não se aplicam</th>'
            "</tr></thead><tbody>" + "".join(linhas) + "</tbody></table></div>")


# ---------------------------------------------------------------- exemplo de cálculo

def _valor_txt(f) -> str:
    if f.valor is None:
        return "—"
    if isinstance(f.valor, (int, float)) and f.id in INDIC:
        _, fmt, casas = INDIC[f.id]
        return html.escape(fmt.format(v=_n(f.valor, casas)))
    return _x(round(f.valor, 2)) if isinstance(f.valor, float) else html.escape(str(f.valor))


def decomposicao(r: dict) -> tuple[list[dict], float, float, float]:
    """Contribuição de cada área para a nota: peso × cobertura × nota ajustada, a dividir pela soma de peso × cobertura."""
    res = r["central"]["blocos"]
    linhas, den = [], 0.0
    for bl in r["blocos"]:
        v = res.get(bl.id)
        if not v or v["ajustado"] is None or bl.grupo != "robustez":
            continue
        w = bl.peso * v["cobertura"]
        den += w
        linhas.append({"id": bl.id, "peso": bl.peso, "cob": v["cobertura"], "bruto": v["bruto"],
                       "mult": r["multiplicadores"].get(bl.id, 1.0), "ajustado": v["ajustado"], "w": w})
    for l in linhas:
        l["contrib"] = l["w"] * l["ajustado"] / den
    composto = sum(l["contrib"] for l in linhas)
    pen = (r.get("contagio") or {}).get("penalizacao") or 0.0
    return linhas, composto, pen, r["score"]


def tabela_decomposicao(r: dict, nome: str) -> str:
    linhas, composto, pen, score = decomposicao(r)
    corpo = "".join(
        f'<tr><th scope="row">{AREAS[l["id"]][0]}</th><td class="num">{_x(l["peso"])}%</td>'
        f'<td class="num">{_n(l["cob"] * 100, 0)}%</td><td class="num opc">{_n(l["bruto"], 1)}</td>'
        f'<td class="num opc">{"×" + _n(l["mult"], 2) if l["mult"] != 1 else "—"}</td>'
        f'<td class="num">{_n(l["ajustado"], 1)}</td><td class="num"><strong>{_n(l["contrib"], 1)}</strong></td></tr>'
        for l in linhas)
    pe = f'<tr><th scope="row">Contágio dos vizinhos</th><td colspan="2"></td><td class="opc" colspan="2"></td><td></td><td class="num">−{_n(pen, 1)}</td></tr>' if pen else ""
    return (f'<div class="tabela"><table class="cmp"><thead><tr><th>Área</th><th class="num">Peso</th>'
            f'<th class="num">Dados</th><th class="num opc">Média dos indicadores</th><th class="num opc">Tendência</th>'
            f'<th class="num">Nota da área</th><th class="num">Conta para a nota</th></tr></thead><tbody>{corpo}{pe}'
            f'<tr><th scope="row">Nota geral</th><td colspan="2"></td><td class="opc" colspan="2"></td><td></td>'
            f'<td class="num"><strong>{_n(score, 1)}</strong></td></tr></tbody></table></div>'
            '<p class="menor">“Conta para a nota” = peso × dados × nota da área, a dividir pela soma de peso × dados de '
            "todas as áreas. Uma área com menos dados pesa menos. A soma da última coluna é a nota.</p>")


def exemplo_calculo(r: dict, nome: str) -> str:
    areas = []
    for bl in r["blocos"]:
        if bl.grupo != "robustez":
            continue
        linhas = []
        for ln in bl.linhas:
            for f in ln.folhas:
                if f.estado == "na":
                    continue
                nota = f'{_n(f.score, 0)}' if f.estado == "ok" and f.score is not None else "falta"
                linhas.append(f'<tr><td>{_nome(f.id, f.nome)}</td><td class="num">{_valor_txt(f) if f.estado == "ok" else "—"}'
                              f'{f" <span class=menor>({f.ano})</span>" if f.ano and f.estado == "ok" else ""}</td>'
                              f'<td class="num">{nota}</td><td class="num">{_x(round(ln.peso * f.peso_sub / 100, 2))}%</td></tr>')
        v = r["central"]["blocos"].get(bl.id) or {}
        areas.append(f'<details><summary>{AREAS[bl.id][0]}: média {_n(v.get("bruto"), 1)}</summary>'
                     f'<div class="tabela"><table><thead><tr><th>Indicador</th><th class="num">Valor</th>'
                     f'<th class="num">Nota</th><th class="num">Peso na área</th></tr></thead><tbody>{"".join(linhas)}'
                     "</tbody></table></div></details>")
    return (f"<p>Primeiro, cada indicador vira uma nota de 0 a 100 com a escala da tabela acima. A média ponderada dos "
            f"indicadores de cada área (só os que existem) dá a nota da área. Abra cada área para ver os números do exemplo "
            f"({html.escape(nome)}):</p>" + "".join(areas)
            + "<p>Depois, as áreas se juntam assim:</p>" + tabela_decomposicao(r, nome))


# ---------------------------------------------------------------- histórico de versões

def _resumo_alteracoes(md: str) -> str:
    """Primeira frase do motivo/critério/problema de um arquivo docs/alteracoes_vX.md."""
    for par in md.split("\n\n")[1:]:
        txt = re.sub(r"\*\*[^*]+\*\*\s*", "", par.strip()).replace("Motivo:", "").strip()
        txt = re.sub(r"`([^`]+)`", r"\1", txt)
        if txt and not txt.startswith(("#", "|", "-")):
            frase = re.split(r"(?<=[.!?])\s", txt, maxsplit=1)[0]
            return frase if len(frase) < 260 else frase[:257].rsplit(" ", 1)[0] + "…"
    return ""


def historico_versoes(raiz: pathlib.Path, saida: pathlib.Path, versao: str) -> str:
    datas = yaml.safe_load((raiz / "docs" / "versoes.yaml").read_text(encoding="utf-8")) or {}
    linhas = []
    for f in sorted((raiz / "docs").glob("alteracoes_v*.md"),
                    key=lambda p: [int(x) for x in re.search(r"v([\d.]+)\.md$", p.name).group(1).split(".")],
                    reverse=True):
        v = re.search(r"v([\d.]+)\.md$", f.name).group(1)
        md = f.read_text(encoding="utf-8")
        corpo = (f'<section class="faixa secao"><p class="migalhas"><a href="tecnico.html#versoes">← Documento técnico</a></p>'
                 f'<article class="relatorio">{md_para_html(md)}</article></section>')
        (saida / f"alteracoes_v{v}.html").write_text(
            pagina(f"Alterações da v{v} — {NOME_SITE}", corpo, raiz="../"), encoding="utf-8")
        info = datas.get(f"v{v}") or {}
        data = info.get("data")
        atual = " <strong>(em uso)</strong>" if v == versao else ""
        linhas.append(f'<tr><td><a href="alteracoes_v{v}.html">v{v}</a>{atual}</td><td class="num">{data or "—"}</td>'
                      f'<td class="menor">{html.escape(info.get("resumo") or _resumo_alteracoes(md))}</td></tr>')
    d0 = (datas.get("v6.7") or {}).get("data")
    linhas.append(f'<tr><td><a href="Sistema_de_Analise_de_Pais_v6.7.html">v6.7</a></td><td class="num">{d0 or "—"}</td>'
                  '<td class="menor">Documento original completo do método (base de todas as versões seguintes).</td></tr>')
    return ('<div class="tabela"><table><thead><tr><th>Versão</th><th class="num">Em uso desde</th><th>O que mudou</th>'
            "</tr></thead><tbody>" + "".join(linhas) + "</tbody></table></div>")


def teste_futuro_html(raiz: pathlib.Path) -> str:
    """Seção com o congelamento da versão e as regras do teste com anos novos (docs/teste_futuro.md)."""
    f = raiz / "docs" / "teste_futuro.md"
    if not f.exists():
        return ""
    return ('<h2 id="teste-futuro">6. Versão congelada e teste com anos novos</h2>'
            + md_para_html(f.read_text(encoding="utf-8").replace("\n## ", "\n### "), saltar_titulo=True))


# ---------------------------------------------------------------- página

def pagina_tecnico(raiz: pathlib.Path, saida: pathlib.Path, cfg: dict, fontes: dict, versao: str,
                   exemplo: tuple[dict, str] | None, ano: int) -> str:
    """Escreve site/metodo/tecnico.html, as páginas de alterações e a configuração resolvida em YAML."""
    (saida / f"config_v{versao}.yaml").write_text(
        f"# Configuração completa do método v{versao}, já com as heranças resolvidas (gerada pelo site).\n"
        + yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    (saida / "fontes.yaml").write_text((raiz / "pipeline" / "fontes.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    n_ind, sem_fonte, tabelas = tabela_indicadores(cfg, fontes)
    pesos = "".join(f'<tr><th scope="row"><a href="#area-{b}">{AREAS[b][0]}</a></th><td class="num">{_x(bl["peso"])}%</td></tr>'
                    for b, bl in cfg["blocos"].items())
    cortes = " · ".join(f"{c} ≥ {_x(v)}" for c, v in cfg["classes"].items() if v)
    ex = ""
    if exemplo:
        r, nome = exemplo
        ex = (f'<h2 id="exemplo">Exemplo completo: {html.escape(nome)} ({ano})</h2>' + exemplo_calculo(r, nome)
              + "<p>Por fim, a classe: a nota dá a classe pelos limites acima; cada alerta grave baixa um degrau, "
                "e os limites de classe se aplicam no fim.</p>")
    corpo = f"""
<section class="faixa secao relatorio">
<p class="migalhas"><a href="../metodo.html">← Como funciona</a></p>
<p class="rotulo">Método v{versao}</p>
<h1>Documento técnico</h1>
<p>Todas as regras do método em uso, geradas automaticamente a partir da configuração que calcula as notas — por isso
este documento corresponde sempre ao que está publicado. Com estes arquivos e o código, qualquer pessoa pode
refazer a nota de qualquer país.</p>
<ul>
<li><a href="config_v{versao}.yaml">Configuração completa v{versao}</a> (YAML, todas as regras numéricas)
· <a href="fontes.yaml">mapa de fontes</a> (que série de que base alimenta cada indicador)</li>
<li><a href="{REPO}">Código-fonte</a> · para refazer tudo: <code>python -m pipeline baixar</code>, depois
<code>python -m pipeline correr --ano {ano}</code></li>
<li><a href="#versoes">Histórico das versões</a> · <a href="#exemplo">exemplo de cálculo passo a passo</a></li>
</ul>

<h2>1. Áreas e pesos</h2>
<p>{n_ind} indicadores em 9 áreas ({sem_fonte} ainda sem fonte automática, que ficam ausentes em todos os países — é por
isso que nenhum país tem dados para mais de {_x(int(cobertura_maxima(cfg, fontes)))}% do que o método avalia). A nota geral é a média das áreas com estes pesos (uma área com poucos dados pesa
menos, em proporção aos dados que tem).</p>
<div class="tabela"><table class="cmp"><thead><tr><th>Área</th><th class="num">Peso</th></tr></thead><tbody>{pesos}</tbody></table></div>

<h2>2. Classes</h2>
<p>{cortes}; abaixo de {_x(cfg["classes"]["Frágil"])}, Crítico.</p>
<h3>Alertas graves</h3>
<p>Um alerta grave baixa a classe um degrau, sem passar abaixo de Frágil; dois ou mais levam a Crítico. A guerra e o
calote da dívida são “existenciais”: se o Estado continua funcionando normalmente, baixam um degrau e o país
fica no máximo em Moderado; se deixou de funcionar, baixam dois degraus.</p>
{alertas_txt(cfg)}
<h3>Limites de classe</h3>
{limites_txt(cfg)}

<h2>3. Dados faltantes, antigos ou estimados</h2>
{dados_em_falta_txt(cfg)}

<h2>4. Perfis de país</h2>
<p>Alguns indicadores não fazem sentido para todos: um país que emite dólares não precisa de reservas em dólares.</p>
{perfis_txt(cfg)}

<h2>5. Todos os indicadores</h2>
<p>“Peso” é o peso dentro da área e, por baixo, no total da nota (com todos os dados presentes). “Valor → nota”
diz que valor dá 100 e qual dá 0; entre os dois, a nota muda em linha reta.</p>
{tabelas}
{ex}
{teste_futuro_html(raiz)}
<h2 id="versoes">Histórico das versões</h2>
<p>Cada versão muda poucas coisas e é testada contra a anterior com os dados de 2005 a 2021 antes de entrar no site.</p>
{historico_versoes(raiz, saida, versao)}
</section>"""
    return pagina(f"Documento técnico v{versao} — {NOME_SITE}", corpo, raiz="../",
                  descricao=f"Todas as regras do método v{versao}: indicadores, pesos, escalas, fontes e alertas.")
