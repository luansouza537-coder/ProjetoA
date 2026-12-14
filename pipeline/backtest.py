"""Backtest: o score de um ano antecipa as crises dos anos seguintes?

Para cada país e ano t calcula-se o score só com dados até t e verifica-se se começa uma crise
(default, bancária ou cambial; resultados/crises.csv) em t+1 … t+H. Só contam crises novas:
o país sai da amostra desse tipo se teve um início de crise do mesmo tipo em t-2 … t ou se,
no caso do default, já está em default em t.

Mede-se o score SEM os vetos existenciais (o veto de default usaria o próprio evento) e a classe
após os vetos macro (“classe provisória”).

Limites: as séries são as revisadas de hoje (não as conhecidas na época) e há dados de t que só
são publicados em t+1; o resultado é por isso um pouco otimista.
"""
from __future__ import annotations

import csv
import math
import pathlib

from motor import analisar
from motor.motor import classificar

from . import risco_bancario

CLASSES = ["Forte", "Moderado", "Intermediário", "Frágil", "Crítico"]
BLOCOS = ["A", "B", "C", "D", "E", "F1", "F2", "G", "H"]
# último ano com dados de cada tipo de crise
COBERTURA = {"default": 2024, "bancaria": 2017, "cambial": 2024}
PERIODOS = [(2005, 2014), (2015, 2021)]   # treino / teste
NOMES = {"default": "Default soberano", "bancaria": "Crise bancária", "cambial": "Crise cambial",
         "qualquer": "Default ou cambial"}


def ler_crises(path: pathlib.Path) -> dict:
    out = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault((r["iso3"], r["tipo"]), set()).add(int(r["ano"]))
    return out


def painel(paises, anos, finais, fontes, eventos, cfg, montar_ano, crises, horizonte=3):
    linhas = []
    for t in anos:
        for meta, entrada in zip(paises, montar_ano(paises, t, finais, fontes, eventos, cfg)):
            iso = meta["iso3"]
            r = analisar(entrada, cfg)
            if r["score"] is None or (r["motivo_condicional"] and "dados insuficientes" in r["motivo_condicional"]):
                continue
            prov = classificar(r["score"], r["central"]["blocos"], r["n_macro"], 0, "funcional", cfg,
                               r["fit_share"])[0]["final"]
            l = {"iso3": iso, "pais": meta["nome"], "ano": t, "score": round(r["score"], 2), "classe": prov,
                 "fit_share": round(r["fit_share"], 1), "rendimento": entrada["grupo_rendimento"],
                 "vetos_macro": ";".join(v["id"] for v in r["vetos"]
                                         if v["estado"] == "acionado" and v["categoria"] in ("macro", "alerta"))}
            todos = {**r["central"]["blocos"], **(r.get("coesao") or {}).get("blocos", {}),
                     **(r.get("longo_prazo") or {}).get("blocos", {})}
            for b in BLOCOS:
                v = todos.get(b, {}).get("ajustado")
                l[f"bloco_{b}"] = None if v is None else round(v, 1)
            rb = risco_bancario.calcular(entrada["dados"], t)
            l["risco_bancario"] = rb["indice"] if rb else None
            em_default = (eventos.get(iso, {}).get(t, {}) or {}).get("default") == "default"
            for tipo, fim in COBERTURA.items():
                inicios = crises.get((iso, tipo), set())
                recente = any(t - 2 <= a <= t for a in inicios) or (tipo == "default" and em_default)
                if t + horizonte > fim or recente:
                    l[tipo] = None                        # fora da amostra deste tipo
                else:
                    l[tipo] = int(any(t < a <= t + horizonte for a in inicios))
            tipos = ["default", "cambial"]      # a bancária só vai até 2017 e mede outra coisa (ver relatório)
            l["qualquer"] = (None if any(l[k] is None for k in tipos) else int(any(l[k] for k in tipos)))
            linhas.append(l)
    return linhas


def auc(scores_crise, scores_sem):
    """P(score de um país sem crise > score de um país com crise); 0,5 = acaso, 1 = perfeito."""
    if not scores_crise or not scores_sem:
        return None
    todos = sorted([(s, 1) for s in scores_crise] + [(s, 0) for s in scores_sem])
    # postos médios (empates)
    postos, i = {}, 0
    while i < len(todos):
        j = i
        while j < len(todos) and todos[j][0] == todos[i][0]:
            j += 1
        for k in range(i, j):
            postos[k] = (i + j + 1) / 2
        i = j
    soma_sem = sum(postos[k] for k, (_, y) in enumerate(todos) if y == 0)
    n0, n1 = len(scores_sem), len(scores_crise)
    return (soma_sem - n0 * (n0 + 1) / 2) / (n0 * n1)


def _auc_de(linhas, alvo, var):
    pares = [(l[var], l[alvo]) for l in linhas if l[alvo] is not None and l[var] is not None]
    return auc([s for s, y in pares if y], [s for s, y in pares if not y]), sum(y for _, y in pares), len(pares)


def _n(x, d=1):
    if x is None:
        return "—"
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


def _ic_auc(a, n1, n0):
    """Intervalo de 95% (Hanley & McNeil 1982)."""
    if a is None or not n1 or not n0:
        return None, None
    q1, q2 = a / (2 - a), 2 * a * a / (1 + a)
    se = math.sqrt((a * (1 - a) + (n1 - 1) * (q1 - a * a) + (n0 - 1) * (q2 - a * a)) / (n1 * n0))
    return max(0.0, a - 1.96 * se), min(1.0, a + 1.96 * se)


def comparar_com_renda(painel_csv: pathlib.Path, pib_pc: dict, reps: int = 300) -> dict:
    """A nota contra uma referência ingênua: o PIB per capita (PPC) do mesmo país e ano t, nos MESMOS país-anos.

    pib_pc: {ISO3: {ano: valor}} (Banco Mundial NY.GDP.PCAP.PP.CD). Devolve, por tipo de crise, o AUC de cada um
    (probabilidade de um país-ano sem crise nos 3 anos seguintes ter valor mais alto do que um com crise), o número
    de país-anos e de crises. Só entram país-anos com nota e PIB per capita."""
    with open(painel_csv, encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    out = {}
    for alvo in ("default", "cambial", "qualquer"):
        pares, pares_por_pais = [], {}
        for l in linhas:
            if l.get(alvo) not in ("0", "1") or not l.get("score"):
                continue
            v = (pib_pc.get(l["iso3"]) or {}).get(str(l["ano"]), (pib_pc.get(l["iso3"]) or {}).get(int(l["ano"])))
            if v:
                pares.append((float(l["score"]), float(v), l[alvo] == "1"))
                pares_por_pais.setdefault(l["iso3"], []).append(pares[-1])
        if not pares or not any(y for *_, y in pares):
            continue
        out[alvo] = {"auc_nota": _auc_pares(pares, 0), "auc_pib": _auc_pares(pares, 1),
                     "obs": len(pares), "crises": sum(y for *_, y in pares),
                     "anos": (min(int(l["ano"]) for l in linhas), max(int(l["ano"]) for l in linhas)),
                     "ic_diferenca": _ic_diferenca(pares_por_pais, reps)}
    return out


def _auc_pares(pares, i):
    return auc([p[i] for p in pares if p[2]], [p[i] for p in pares if not p[2]])


def _ic_diferenca(por_pais: dict, reps: int) -> tuple[float, float] | None:
    """IC 95% da diferença AUC(nota) − AUC(PIB per capita), reamostrando países inteiros (os anos seguidos do
    mesmo país não são independentes). Semente fixa: o resultado é reproduzível."""
    import random
    if reps <= 0:
        return None
    rnd, paises, difs = random.Random(42), sorted(por_pais), []
    for _ in range(reps):
        amostra = [p for _ in paises for p in por_pais[rnd.choice(paises)]]
        a, b = _auc_pares(amostra, 0), _auc_pares(amostra, 1)
        if a is not None and b is not None:
            difs.append(a - b)
    difs.sort()
    return (difs[int(0.025 * len(difs))], difs[int(0.975 * len(difs)) - 1]) if difs else None


def relatorio(linhas, anos, cfg, horizonte=3) -> str:
    alvos = ["default", "cambial", "qualquer", "bancaria"]
    out = [f"# Backtest do método v{cfg['versao']} — {anos[0]}–{anos[-1]}", "",
           f"Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise "
           f"nos {horizonte} anos seguintes (*t*+1 … *t*+{horizonte}). Só contam crises novas (o país sai da amostra "
           "desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). "
           "Mede-se o score sem os vetos existenciais e a classe após os vetos macro.", "",
           f"Amostra: {len(linhas)} observações país-ano · {len({l['iso3'] for l in linhas})} países.", "",
           "> **Limites.** As séries são as revistas de hoje, não as que se conheciam na época, e alguns dados de *t* "
           "só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults "
           "até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo "
           "país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).", ""]

    out += ["## 1. O score separa os países com crise dos outros?", "",
            "AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise "
            "(0,5 = acaso; 0,7 = útil; 0,8+ = bom).", "",
            "| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |",
            "|---|---|---|---|---|---|---|"]
    for alvo in alvos:
        sub = [l for l in linhas if l[alvo] is not None]
        if not sub:
            continue
        a, n1, nt = _auc_de(sub, alvo, "score")
        lo, hi = _ic_auc(a, n1, nt - n1)
        anos_a = sorted({l["ano"] for l in sub})
        out.append(f"| {NOMES[alvo]} | {anos_a[0]}–{anos_a[-1]} | {nt} | {n1} | {_n(100 * n1 / nt)}% | "
                   f"**{_n(a, 2)}** | {_n(lo, 2)}–{_n(hi, 2)} |")

    out += ["", "**Por período** (calibrar com o 1.º, confirmar com o 2.º):", "",
            "| Crise | AUC 2005–2014 | AUC 2015–2021 |", "|---|---|---|"]
    for alvo in ["default", "cambial", "qualquer"]:
        cel = []
        for a0, a1 in PERIODOS:
            sub = [l for l in linhas if a0 <= l["ano"] <= a1]
            a, n1, _ = _auc_de(sub, alvo, "score")
            cel.append(f"{_n(a, 2)} ({n1} crises)")
        out.append(f"| {NOMES[alvo]} | " + " | ".join(cel) + " |")

    out += ["", "## 2. Taxa de crise por classe", "",
            "Porcentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.", "",
            "| Classe | " + " | ".join(NOMES[a] for a in alvos) + " |",
            "|---|" + "---|" * len(alvos)]
    for c in CLASSES:
        cel = []
        for alvo in alvos:
            sub = [l for l in linhas if l["classe"] == c and l[alvo] is not None]
            k = sum(l[alvo] for l in sub)
            cel.append(f"{_n(100 * k / len(sub))}% ({k}/{len(sub)})" if sub else "—")
        out.append(f"| {c} | " + " | ".join(cel) + " |")
    out.append("")
    for alvo in ["default", "cambial"]:
        fortes = [l for l in linhas if l["classe"] in ("Forte", "Moderado") and l[alvo] is not None]
        frageis = [l for l in linhas if l["classe"] in ("Frágil", "Crítico") and l[alvo] is not None]
        if fortes and frageis and sum(l[alvo] for l in fortes):
            r_f = sum(l[alvo] for l in frageis) / len(frageis)
            r_o = sum(l[alvo] for l in fortes) / len(fortes)
            out.append(f"- **{NOMES[alvo]}:** os países Frágeis/Críticos tiveram {_n(r_f / r_o)} vezes mais "
                       f"crises do que os Fortes/Moderados ({_n(100 * r_f)}% contra {_n(100 * r_o)}%).")
        elif frageis:
            out.append(f"- **{NOMES[alvo]}:** nenhum país Forte/Moderado teve esta crise; "
                       f"{_n(100 * sum(l[alvo] for l in frageis) / len(frageis))}% dos Frágeis/Críticos tiveram.")

    sub = [l for l in linhas if l.get("risco_bancario") is not None and l["bancaria"] is not None]
    if sub:
        a, n1, nt = _auc_de(sub, "bancaria", "risco_bancario")
        out += ["", "### Risco de crise bancária (indicador à parte, fora da nota)", "",
                "A nota não antecipa as crises bancárias. O índice de risco bancário (`pipeline/risco_bancario.py`: "
                "crédito acima da tendência, subida do crédito, nível do crédito, dívida das famílias e capital dos "
                f"bancos) tem AUC de **{_n(1 - a, 2)}** ({n1} crises em {nt} país-anos; valor alto = risco).", "",
                "| Risco bancário | País-anos | Com crise bancária nos 3 anos seguintes |", "|---|---|---|"]
        for nome, lo, hi in [("Baixo (< 25)", 0, 25), ("Médio (25–50)", 25, 50), ("Alto (≥ 50)", 50, 101)]:
            g = [l for l in sub if lo <= l["risco_bancario"] < hi]
            k = sum(l["bancaria"] for l in g)
            out.append(f"| {nome} | {len(g)} | {_n(100 * k / len(g)) if g else '—'}% ({k}) |")

    out += ["", "### Vetos macro e alertas: taxa de crise quando acionados", "",
            "| Veto | País-anos acionado | " + " | ".join(NOMES[a] for a in alvos) + " |",
            "|---|---|" + "---|" * len(alvos)]
    ids = sorted({v for l in linhas for v in (l["vetos_macro"] or "").split(";") if v})
    for vid in ids:
        com = [l for l in linhas if vid in (l["vetos_macro"] or "").split(";")]
        cel = []
        for alvo in alvos:
            c = [l for l in com if l[alvo] is not None]
            sem = [l for l in linhas if l[alvo] is not None and l not in com]
            if not c or not sem:
                cel.append("—")
                continue
            tc, ts = sum(l[alvo] for l in c) / len(c), sum(l[alvo] for l in sem) / len(sem)
            cel.append(f"{_n(100 * tc)}% vs {_n(100 * ts)}%")
        out.append(f"| {vid} | {len(com)} | " + " | ".join(cel) + " |")
    out.append("\n*Taxa com o veto acionado vs taxa sem ele.*")

    out += ["", "## 3. Que blocos antecipam melhor?", "",
            "AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não "
            "ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.", "",
            "| Bloco | " + " | ".join(NOMES[a] for a in alvos) + " |", "|---|" + "---|" * len(alvos)]
    for b in BLOCOS + ["fit_share"]:
        var = b if b == "fit_share" else f"bloco_{b}"
        cel = []
        for alvo in alvos:
            a, n1, nt = _auc_de(linhas, alvo, var)
            cel.append("—" if a is None or n1 < 10 else _n(a, 2))
        nome = "Fit share" if b == "fit_share" else b
        out.append(f"| {nome} | " + " | ".join(cel) + " |")

    out += ["", "## 4. Por grupo de renda (default ou cambial)", "",
            "| Grupo | Obs. | Com crise | AUC |", "|---|---|---|---|"]
    for g in ["alto", "medio_alto", "medio_baixo", "baixo"]:
        sub = [l for l in linhas if l["rendimento"] == g]
        a, n1, nt = _auc_de(sub, "qualquer", "score")
        if nt:
            out.append(f"| {g.replace('_', ' ')} | {nt} | {n1} | {_n(a, 2)} |")

    out += ["", "## 5. Os maiores erros", "",
            "### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)", "",
            "| País | Ano *t* | Score | Classe | Crise |", "|---|---|---|---|---|"]
    falhas = []
    for alvo in ["default", "bancaria", "cambial"]:
        for l in linhas:
            if l[alvo] and l["classe"] in ("Forte", "Moderado"):
                falhas.append((l["pais"], l["ano"], l["score"], l["classe"], NOMES[alvo]))
    vistos = set()
    for f in sorted(falhas, key=lambda f: -f[2]):
        if (f[0], f[4]) in vistos:
            continue
        vistos.add((f[0], f[4]))
        out.append(f"| {f[0]} | {f[1]} | {_n(f[2])} | {f[3]} | {f[4]} |")
        if len(vistos) >= 25:
            break

    out += ["", "### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)", "",
            "| País | Anos | Score médio |", "|---|---|---|"]
    alarmes = {}
    for l in linhas:
        if l["classe"] == "Crítico" and l["qualquer"] == 0:
            alarmes.setdefault(l["pais"], []).append(l)
    for p, ls in sorted(alarmes.items(), key=lambda kv: -len(kv[1]))[:20]:
        anos_p = sorted(x["ano"] for x in ls)
        out.append(f"| {p} | {', '.join(map(str, anos_p))} | {_n(sum(x['score'] for x in ls) / len(ls))} |")
    if not alarmes:
        out.append("| — | — | — |")
    out.append("")
    return "\n".join(out) + "\n"
