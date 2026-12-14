"""Sensibilidade aos pesos das áreas: o ranking e a previsão de crises mudam muito com outros pesos?

Cinco esquemas: os pesos do método, pesos iguais e três inclinações (econômica, social, institucional) que mudam
a parte de cada grupo de áreas mantendo as proporções dentro do grupo. Para cada um:
- 2025: correlação de ordem com o ranking atual, países que mudam de classe e os que mais sobem e descem;
- backtest 2005–2021 (se já correu: `python -m pipeline backtest --pesos ESQUEMA`): AUC e diferença face aos pesos
  atuais, com intervalo de confiança por bootstrap emparelhado por país (anos do mesmo país não são independentes).
"""
from __future__ import annotations

import bisect
import copy
import csv
import html
import pathlib
import random

GRUPOS = {"eco": ["A", "B", "C", "D"], "soc": ["E", "F1", "G"], "inst": ["F2", "H"]}
GRUPOS_TXT = {"eco": "economia e finanças (áreas 1–4)", "soc": "condições de vida, Estado e população (5, 6 e 8)",
              "inst": "governança e liberdades (7 e 9)"}
ESQUEMAS = {
    "atuais": ("Pesos do método", None),
    "iguais": ("Pesos iguais", "iguais"),
    "economico": ("Mais peso à economia", {"eco": 60, "soc": 25, "inst": 15}),
    "social": ("Mais peso às condições de vida", {"eco": 35, "soc": 45, "inst": 20}),
    "institucional": ("Mais peso às instituições", {"eco": 40, "soc": 25, "inst": 35}),
}
ALVOS = {"default": "Deixar de pagar a dívida", "cambial": "Crise de moeda", "qualquer": "Qualquer das duas"}


def aplicar(cfg: dict, esquema: str) -> dict:
    """Cópia da configuração com os pesos das áreas do esquema (a versão ganha o sufixo -pesos-ESQUEMA)."""
    alvo = ESQUEMAS[esquema][1]
    novo = copy.deepcopy(cfg)
    if alvo is None:
        return novo
    blocos = novo["blocos"]
    if alvo == "iguais":
        for b in blocos.values():
            b["peso"] = 100 / len(blocos)
    else:
        for g, bs in GRUPOS.items():
            t = sum(cfg["blocos"][b]["peso"] for b in bs)
            for b in bs:
                blocos[b]["peso"] = cfg["blocos"][b]["peso"] * alvo[g] / t
    novo["versao"] = f"{cfg['versao']}-pesos-{esquema}"
    return novo


def pesos_grupo(cfg: dict) -> dict[str, float]:
    return {g: sum(cfg["blocos"][b]["peso"] for b in bs) for g, bs in GRUPOS.items()}


# ---------------------------------------------------------------- 2025

def _ordens(xs: dict) -> dict:
    ordem = sorted(xs, key=lambda k: -xs[k])
    return {k: i for i, k in enumerate(ordem)}


def spearman(a: dict, b: dict) -> float:
    ks = [k for k in a if k in b]
    ra, rb = _ordens({k: a[k] for k in ks}), _ordens({k: b[k] for k in ks})
    n = len(ks)
    return 1 - 6 * sum((ra[k] - rb[k]) ** 2 for k in ks) / (n * (n * n - 1))


def resultados_2025(entradas: dict, cfg: dict, analisar) -> dict[str, dict]:
    """{esquema: {iso: (nota, classe)}} só para países com nota."""
    out = {}
    for esq in ESQUEMAS:
        c = aplicar(cfg, esq)
        c["monte_carlo"]["ativo"] = False
        res = {}
        for iso, e in entradas.items():
            r = analisar(e, c)
            if r["score"] is None or not r.get("classificacao") or r.get("condicional"):
                continue
            res[iso] = (r["score"], r["classificacao"][0]["final"])
        out[esq] = res
    return out


# ---------------------------------------------------------------- backtest

def _auc(xs: list[tuple[float, bool]]) -> float | None:
    pos = sorted(x for x, y in xs if y)
    neg = [x for x, y in xs if not y]
    if not pos or not neg:
        return None
    t = 0.0
    for n in neg:          # nota mais alta nos países sem crise = bom (AUC > 0,5)
        lo, hi = bisect.bisect_left(pos, n), bisect.bisect_right(pos, n)
        t += lo + 0.5 * (hi - lo)
    return t / (len(pos) * len(neg))


def _ler_painel(f: pathlib.Path) -> dict:
    with open(f, encoding="utf-8") as fh:
        return {(r["iso3"], r["ano"]): r for r in csv.DictReader(fh)}


def comparar_backtest(base: pathlib.Path, outro: pathlib.Path, reps: int = 400, semente: int = 1) -> dict:
    """{alvo: (auc_base, auc_outro, dif, ic_baixo, ic_alto)}; as crises são as do painel de base."""
    pb, po = _ler_painel(base), _ler_painel(outro)
    out = {}
    for alvo in ALVOS:
        ks = [k for k in pb if k in po and pb[k][alvo] in ("0", "1") and pb[k]["score"] and po[k]["score"]]
        y = {k: pb[k][alvo] == "1" for k in ks}
        sb, so = {k: float(pb[k]["score"]) for k in ks}, {k: float(po[k]["score"]) for k in ks}
        por = {}
        for k in ks:
            por.setdefault(k[0], []).append(k)
        isos = sorted(por)
        rng = random.Random(semente)
        difs = []
        for _ in range(reps):
            am = [k for i in rng.choices(isos, k=len(isos)) for k in por[i]]
            a, b = _auc([(sb[k], y[k]) for k in am]), _auc([(so[k], y[k]) for k in am])
            if a is not None and b is not None:
                difs.append(b - a)
        difs.sort()
        a0, b0 = _auc([(sb[k], y[k]) for k in ks]), _auc([(so[k], y[k]) for k in ks])
        lo, hi = difs[int(0.025 * len(difs))], difs[int(0.975 * len(difs)) - 1]
        out[alvo] = (a0, b0, b0 - a0, lo, hi)
    return out


# ---------------------------------------------------------------- página

def _n(x, d=1):
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


def _sinal(x, d=3):
    return ("+" if x >= 0 else "−") + _n(abs(x), d)


def pagina(cfg: dict, res: dict, nomes: dict, painel_dir: pathlib.Path, pagina_fn, nome_site: str) -> str:
    base = res["atuais"]
    linhas_2025, movimentos = [], []
    for esq, (nome, alvo) in ESQUEMAS.items():
        r = res[esq]
        c = aplicar(cfg, esq)
        pg = pesos_grupo(c)
        grupos = " · ".join(f"{_n(pg[g], 0)}%" for g in GRUPOS)
        if esq == "atuais":
            linhas_2025.append(f'<tr><th scope="row">{nome}</th><td class="num">{grupos}</td><td class="num">—</td>'
                               f'<td class="num">—</td></tr>')
            continue
        rho = spearman({k: v[0] for k, v in base.items()}, {k: v[0] for k, v in r.items()})
        comuns = [k for k in base if k in r]
        muda = [k for k in comuns if base[k][1] != r[k][1]]
        linhas_2025.append(f'<tr><th scope="row">{nome}</th><td class="num">{grupos}</td><td class="num">{_n(rho, 2)}</td>'
                           f'<td class="num">{len(muda)} de {len(comuns)}</td></tr>')
        difs = sorted(((r[k][0] - base[k][0], k) for k in comuns), reverse=True)
        sobe = ", ".join(f"{html.escape(nomes.get(k, k))} {_sinal(d, 0)}" for d, k in difs[:3])
        desce = ", ".join(f"{html.escape(nomes.get(k, k))} {_sinal(d, 0)}" for d, k in difs[::-1][:3])
        movimentos.append(f"<li><strong>{nome}:</strong> sobem mais {sobe}; descem mais {desce}.</li>")

    bt_html = ""
    p_base = painel_dir / f"v{cfg['versao']}" / "painel.csv"
    linhas_bt, frases = [], []
    if p_base.exists():
        for esq, (nome, _) in ESQUEMAS.items():
            if esq == "atuais":
                continue
            p = painel_dir / f"v{cfg['versao']}-pesos-{esq}" / "painel.csv"
            if not p.exists():
                continue
            comp = comparar_backtest(p_base, p)
            cels = []
            for alvo in ALVOS:
                a0, b0, d, lo, hi = comp[alvo]
                claro = "melhor" if lo > 0 else "pior" if hi < 0 else ""
                cels.append(f'<td class="num">{_n(b0, 3)}<br><span class="menor">{_sinal(d)} '
                            f'[{_sinal(lo)}; {_sinal(hi)}]{" · " + claro if claro else ""}</span></td>')
            if not linhas_bt:
                linhas_bt.append(f'<tr><th scope="row">Pesos do método</th>'
                                 + "".join(f'<td class="num">{_n(comp[a][0], 3)}</td>' for a in ALVOS) + "</tr>")
            linhas_bt.append(f'<tr><th scope="row">{nome}</th>{"".join(cels)}</tr>')
            melhor = [ALVOS[a].lower() for a in ALVOS if comp[a][3] > 0]
            pior = [ALVOS[a].lower() for a in ALVOS if comp[a][4] < 0]
            partes = ([f"claramente melhor em “{', '.join(melhor)}”"] if melhor else []) + \
                     ([f"claramente pior em “{', '.join(pior)}”"] if pior else [])
            frases.append(f"<li><strong>{nome}:</strong> " + ("; ".join(partes) if partes else
                          "sem diferença clara (dentro da margem de erro)") + ".</li>")
    if linhas_bt:
        bt_html = ('<h2>Que pesos antecipam melhor as crises?</h2>'
                   '<p>Backtest de 2005 a 2021: a nota que cada país teria em cada ano, com cada esquema de pesos, e as crises '
                   'dos 3 anos seguintes. AUC: 0,5 é acaso, 1 é perfeito. Por baixo, a diferença face aos pesos do método e o '
                   'intervalo de confiança de 95% (bootstrap por país); “melhor” ou “pior” só quando o intervalo não inclui zero.</p>'
                   '<div class="tabela"><table class="cmp"><thead><tr><th>Esquema</th>'
                   + "".join(f'<th class="num">{t}</th>' for t in ALVOS.values())
                   + f'</tr></thead><tbody>{"".join(linhas_bt)}</tbody></table></div>')

    grupos_txt = "; ".join(f"{GRUPOS_TXT[g]}" for g in GRUPOS)
    corpo = f"""
<section class="faixa secao relatorio">
<p class="migalhas"><a href="validacao.html">← O método é confiável?</a></p>
<p class="rotulo">Método v{cfg['versao']}</p>
<h1>E se os pesos fossem outros?</h1>
<p>Os pesos das áreas são uma escolha. Para ver quanto pesam no resultado, recalculamos tudo com quatro esquemas
alternativos. Os grupos de áreas são três: {grupos_txt}. A coluna “grupos” dá o peso de cada um, por esta ordem.</p>
<h2>O ranking de 2025 muda muito?</h2>
<p>Correlação de ordem: 1 quer dizer que a ordem dos países é igual à dos pesos do método.</p>
<div class="tabela"><table class="cmp"><thead><tr><th>Esquema</th><th class="num">Grupos</th>
<th class="num">Correlação de ordem</th><th class="num">Países que mudam de classe</th></tr></thead>
<tbody>{"".join(linhas_2025)}</tbody></table></div>
<ul>{"".join(movimentos)}</ul>
{bt_html}
<h2>Por que estes pesos</h2>
{"<p>Face aos pesos do método, no backtest:</p><ul>" + "".join(frases) + "</ul>" if frases else ""}
<p>Os pesos do método ficam a meio: a maior parte para a economia e as finanças (que antecipam as crises), e
uma parte importante para as condições de vida e as instituições, porque um país não é sólido só por ter as contas
em ordem. Quem preferir outra ponderação pode recalcular com os dados abertos e o código.</p>
</section>"""
    return pagina_fn(f"Sensibilidade aos pesos — {nome_site}", corpo,
                     descricao="Quanto mudam o ranking e a previsão de crises com outros pesos das áreas.")
