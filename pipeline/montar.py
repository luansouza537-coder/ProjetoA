"""Montagem dos ficheiros de entrada do motor, por país e ano de referência."""
from __future__ import annotations

import datetime as dt
import math
import statistics

from .baixar import chave, url_serie

NOMES_FONTE = {"wb": "Banco Mundial WDI", "imf": "FMI", "wgi": "Banco Mundial WGI"}


# ---------------------------------------------------------------- séries derivadas pelo método

def _reer_desvio(s):
    reer = s["reer"]
    out = {}
    for t, v in reer.items():
        ant = [reer[a] for a in range(t - 10, t) if a in reer]
        if len(ant) >= 8:
            out[t] = abs(v / statistics.mean(ant) - 1) * 100
    return out


def _juros_receita(s):
    p, g, r = s["primario"], s["global"], s["receita"]
    return {t: (p[t] - g[t]) / r[t] * 100 for t in p if t in g and t in r and r[t]}


def _ied_liquido(s):
    i, y = s["ied"], s["pib"]
    return {t: -i[t] / y[t] * 100 for t in i if t in y and y[t]}


def _crescimento(s):
    x = s["nivel"]
    return {t: (x[t] / x[t - 1] - 1) * 100 for t in x if t - 1 in x and x[t - 1]}


def _migracao(s):
    m, p = s["netm"], s["pop"]
    return {t: m[t] / p[t] * 100 for t in m if t in p and p[t]}


LAMBDA_HP_ANUAL = 400_000 / 4 ** 4    # λ do BIS (trimestral, 400 000) convertido para dados anuais (Ravn–Uhlig)
MIN_ANOS_GAP = 10


def tendencia_hp(y: list[float], lam: float) -> list[float]:
    """Filtro Hodrick–Prescott: resolve (I + λ D'D) τ = y."""
    import numpy as np
    n = len(y)
    d = np.zeros((n - 2, n))
    for i in range(n - 2):
        d[i, i:i + 3] = [1, -2, 1]
    return list(np.linalg.solve(np.eye(n) + lam * d.T @ d, np.asarray(y, dtype=float)))


def emendar_credito(atual: dict, historico: dict, max_buraco: int = 2) -> dict:
    """Completa a série atual com a histórica (escalada pelo rácio no 1.º ano comum) nos anos em falta,
    e interpola buracos de até `max_buraco` anos. Nos países do euro a série do WDI só começa em 2001."""
    c = dict(atual)
    comuns = sorted(set(atual) & set(historico))
    if comuns and historico[comuns[0]]:
        k = atual[comuns[0]] / historico[comuns[0]]
        for a, v in historico.items():
            if a < comuns[0]:
                c.setdefault(a, v * k)
    anos = sorted(c)
    for a0, a1 in zip(anos, anos[1:]):
        if 1 < a1 - a0 <= max_buraco + 1:
            for a in range(a0 + 1, a1):
                c[a] = c[a0] + (c[a1] - c[a0]) * (a - a0) / (a1 - a0)
    return c


def _credit_gap(s):
    """Credit-to-GDP gap à maneira do BIS: crédito/PIB menos a tendência HP calculada só com os anos até t
    (filtro unilateral — não usa informação futura). Precisa de ≥ 10 anos seguidos."""
    c = emendar_credito(s["credito"], s.get("historico") or {})
    out = {}
    for t in sorted(c):
        anos = []
        a = t
        while a in c:                    # só o troço contínuo que acaba em t
            anos.insert(0, a)
            a -= 1
        if len(anos) >= MIN_ANOS_GAP:
            out[t] = float(c[t] - tendencia_hp([c[x] for x in anos], LAMBDA_HP_ANUAL)[-1])
    return out


DERIVADOS = {"credit_gap": _credit_gap, "reer_desvio": _reer_desvio, "juros_receita": _juros_receita, "ied_liquido": _ied_liquido,
             "crescimento": _crescimento, "migracao": _migracao}


def percentis_wgi(est: dict, paises: set[str]) -> dict:
    """Percentil (0–100) de cada país entre todos os países, por ano — a definição original do WGI."""
    por_ano: dict[int, dict[str, float]] = {}
    for iso, s in est.items():
        if iso in paises:
            for t, v in s.items():
                por_ano.setdefault(t, {})[iso] = v
    out: dict[str, dict[int, float]] = {}
    for t, vals in por_ano.items():
        n = len(vals)
        if n < 2:
            continue
        ordem = sorted(vals.values())
        for iso, v in vals.items():
            abaixo = sum(1 for x in ordem if x < v)
            out.setdefault(iso, {})[t] = 100 * abaixo / (n - 1)
    return out


# ---------------------------------------------------------------- montagem

def series_do_indicador(spec: dict, brutos: dict, paises: set[str]) -> dict:
    """Série final {ISO3: {ano: valor}} de um indicador."""
    if "series" not in spec:
        s = brutos[chave(spec)]
        esc = spec.get("escala", 1)
        return {iso: {t: v * esc for t, v in serie.items()} for iso, serie in s.items()}
    if spec["derivado"] == "percentil_wgi":
        return percentis_wgi(brutos[chave(spec["series"]["est"])], paises)
    f = DERIVADOS[spec["derivado"]]
    out = {}
    for iso in paises:
        partes = {k: brutos[chave(s)].get(iso, {}) for k, s in spec["series"].items()}
        if all(v for k, v in partes.items() if not spec["series"][k].get("opcional")):
            r = f(partes)
            if r:
                out[iso] = r
    return out


def _descricao_fonte(spec: dict) -> tuple[str, str]:
    series = list(spec["series"].values()) if "series" in spec else [spec]
    partes, urls = [], []
    for s in series:
        nome = "Banco Mundial WGI" if s.get("source") == 3 else spec.get("nome_fonte") or NOMES_FONTE[s["fonte"]]
        partes.append(f"{nome} ({s['codigo']})")
        urls.append(url_serie(s, (2000, 2026)))
    return "; ".join(partes), urls[0]


def perfis_de(iso: str, fontes: dict) -> list[str]:
    p = [k for k, lista in fontes["perfis"].items() if iso in lista]
    return p or ["P4"]


def montar_pais(pais_meta: dict, ano_ref: int, finais: dict, fontes: dict, eventos: dict) -> dict:
    iso = pais_meta["iso3"]
    hoje = dt.date.today().isoformat()
    dados = {}
    for ind, spec in fontes["indicadores"].items():
        serie = finais[ind].get(iso) or {}
        anos = [a for a, v in serie.items() if a <= ano_ref and v is not None and math.isfinite(v)]
        if not anos:
            continue
        ano = max(anos)
        tipo = spec.get("tipo", "observado")
        fontes_usadas = list(spec["series"].values()) if "series" in spec else [spec]
        if any(s["fonte"] == "imf" for s in fontes_usadas) and ano >= fontes["projecao_desde"]:
            tipo = "projecao"
        fonte, url = _descricao_fonte(spec)
        e = {"valor": round(serie[ano], 4), "tipo": tipo, "ano": ano, "fonte": fonte, "url": url, "acesso": hoje}
        if ano - 5 in serie:
            e["valor_5a"] = round(serie[ano - 5], 4)
        if spec.get("nota"):
            e["nota"] = spec["nota"]
        dados[ind] = e

    ev = (eventos.get(iso) or {}).get(ano_ref) or (eventos.get(iso) or {}).get(str(ano_ref)) or {}
    entrada = {
        "pais": pais_meta["nome"],
        "iso3": iso,
        "regiao": pais_meta["regiao"],
        "ano_referencia": ano_ref,
        "perfis": perfis_de(iso, fontes),
        "grupo_rendimento": fontes["rendimento"].get(pais_meta["rendimento"], "baixo"),
        "acesso_mercado": pais_meta["emprestimo"] not in fontes["sem_acesso_mercado"],
        "divida_predominante_fx": bool(ev.get("divida_predominante_fx", False)),
        "racionamento_divisas": ev.get("racionamento_divisas"),
        "eventos": {k: v for k, v in ev.items() if k not in ("divida_predominante_fx", "racionamento_divisas", "teste_funcionalidade")},
        "teste_funcionalidade": ev.get("teste_funcionalidade") or {},
        "dados": dados,
    }
    if entrada["racionamento_divisas"] is None:
        entrada.pop("racionamento_divisas")
    return entrada
