"""Relatório de cobertura dos dados: que países e indicadores têm dados, e porque há países sem classificação.

    python -m pipeline cobertura --ano 2025      # lê dados/auto/<ano>/ (gerado por `correr`)
"""
from __future__ import annotations

import collections
import csv
import pathlib

import yaml

from motor import analisar

NAO_COBERTOS = {"TWN": "Taiwan", "VAT": "Vaticano", "COK": "Ilhas Cook", "NIU": "Niuê", "ESH": "Sara Ocidental"}


def peso_sem_fonte(cfg: dict, fontes: dict) -> float:
    """Peso global (%) das folhas do método sem série automática (derivadas pelo motor e pendentes não contam)."""
    tot = 0.0
    for b in cfg["blocos"].values():
        for lid, linha in b["indicadores"].items():
            folhas = linha["sub"].items() if "sub" in linha else [(lid, linha)]
            for fid, folha in folhas:
                if fid in fontes["indicadores"] or folha.get("derivado") or folha.get("estado") == "pendente":
                    continue
                w = float(folha["peso"]) / 100 if "sub" in linha else 1.0
                tot += float(b["peso"]) * float(linha["peso"]) / 100 * w
    return tot


def relatorio(raiz: pathlib.Path, ano: int, cfg: dict) -> str:
    pasta = raiz / "dados" / "auto" / str(ano)
    fontes = yaml.safe_load((raiz / "pipeline" / "fontes.yaml").read_text(encoding="utf-8"))
    with open(raiz / "dados" / "nomes_pt.csv", encoding="utf-8") as f:
        nomes = {r["iso3"]: r["nome"] for r in csv.DictReader(f)}
    cm = cfg["cobertura_minima"]
    tem, antigo, estimado, n = collections.Counter(), collections.Counter(), collections.Counter(), 0
    linhas_pais, sem = [], []
    for f in sorted(pasta.glob("*.yaml")):
        entrada = yaml.safe_load(f.read_text(encoding="utf-8"))
        iso = f.stem
        n += 1
        for k, v in entrada["dados"].items():
            if v.get("imputado"):                 # estimado a partir de países parecidos: não é dado do país
                estimado[k] += 1
                continue
            tem[k] += 1
            if v.get("ano") is not None and v["ano"] <= ano - 5:
                antigo[k] += 1
        r = analisar(entrada, cfg)
        blocos = r["central"]["blocos"]
        com = [b for b, v in blocos.items() if v["cobertura"] is not None and v["cobertura"] >= cm["cobertura_bloco"]]
        insuf = bool(r["motivo_condicional"]) and "dados insuficientes" in r["motivo_condicional"]
        proprios = sum(1 for v in entrada["dados"].values() if not v.get("imputado"))
        linhas_pais.append((nomes.get(iso, iso), iso, proprios, r["fit_share"], len(com), insuf))
        if insuf:
            faltam = [b for b in blocos if b not in com]
            partes = []
            if len(com) < cm["blocos"]:
                partes.append(f"só {len(com)} blocos com ≥ 50% dos dados (mínimo {cm['blocos']})")
            if r["fit_share"] < cfg["fit_share"]["limiar_condicional"]:
                partes.append(f"fit share de {r['fit_share']:.0f}% (mínimo {cfg['fit_share']['limiar_condicional']}%)")
            motivo = "; ".join(partes)
            if not set(com) & set(cm["pelo_menos_um_de"]):
                motivo += f"; nenhum de {', '.join(cm['pelo_menos_um_de'])}"
            if cm.get("pelo_menos_um_macro") and not set(com) & set(cm["pelo_menos_um_macro"]):
                motivo += f"; nenhum bloco macro ({', '.join(cm['pelo_menos_um_macro'])})"
            sem.append((nomes.get(iso, iso), proprios, motivo.lstrip("; "), ", ".join(faltam)))

    ok = [l for l in linhas_pais if not l[5]]
    sem_fonte = peso_sem_fonte(cfg, fontes)
    fs = sorted(l[3] for l in ok)
    out = [f"# Cobertura dos dados — {ano}", "",
           f"**{n} países e territórios** na base do Banco Mundial (inclui os 193 Estados-membros da ONU). "
           f"**{len(ok)} classificados**, **{len(sem)} sem dados suficientes**.", "",
           f"Fora da base: {', '.join(NAO_COBERTOS.values())} — o Banco Mundial não os cobre; só com dados manuais.", "",
           f"Dados usados (fit share) nos classificados: mínimo {fs[0]:.0f}%, mediana {fs[len(fs) // 2]:.0f}%, "
           f"máximo {fs[-1]:.0f}%. {sem_fonte:.0f}% do peso do método (v{cfg['versao']}) ainda não tem fonte automática.", "",
           "## Países sem classificação", "",
           "| País | Indicadores com dado | Motivo | Blocos em falta |", "|---|---|---|---|"]
    out += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in sorted(sem)]
    out += ["", "## Países classificados com menos dados (fit share < 55%)", "",
            "| País | Indicadores | Fit share |", "|---|---|---|"]
    out += [f"| {l[0]} | {l[2]} | {l[3]:.0f}% |" for l in sorted(ok, key=lambda l: l[3]) if l[3] < 55]
    out += ["", f"## Cobertura por indicador ({len(fontes['indicadores'])} automáticos)", "",
            "Países com dado próprio (de " + str(n) + "), quantos têm o último dado com 5 ou mais anos e quantos "
            "recebem um valor estimado a partir de países parecidos (imputação prudente).", "",
            "| Indicador | Países com dado | % | Dado com ≥ 5 anos | Estimados |", "|---|---|---|---|---|"]
    for k in sorted(fontes["indicadores"], key=lambda k: tem[k]):
        out.append(f"| {k} | {tem[k]} | {100 * tem[k] / n:.0f}% | {antigo[k]} | {estimado[k] or ''} |")
    out += ["", "Notas: a dívida externa e o serviço da dívida só são publicados para países em desenvolvimento "
            "(nos avançados não se aplicam pelo perfil); o REER do Banco Mundial cobre cerca de 90 países.", ""]
    return "\n".join(out)
