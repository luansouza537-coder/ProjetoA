"""Conversão de valores em scores individuais (Secção 4.1)."""
from __future__ import annotations

import math


def _pontos(esc: dict) -> list[tuple[float, float]]:
    t = esc["tipo"]
    if t == "banda":
        v, r = float(esc["verde"]), float(esc["vermelho"])
        m = float(esc.get("mid", (v + r) / 2))
        pts = [(r, 0.0), (m, 50.0), (v, 100.0)]
    elif t == "u":
        vl, vh = map(float, esc["verde"])
        rl, rh = map(float, esc["vermelho"])
        ml, mh = map(float, esc.get("mid", [(vl + rl) / 2, (vh + rh) / 2]))
        pts = [(rl, 0.0), (ml, 50.0), (vl, 100.0), (vh, 100.0), (mh, 50.0), (rh, 0.0)]
    else:
        raise ValueError(f"escala sem pontos: {t}")
    return sorted(pts)


def validar_escala(esc: dict) -> None:
    t = esc.get("tipo")
    if t in ("banda", "u"):
        pts = _pontos(esc)
        xs = [p[0] for p in pts]
        if len(set(xs)) != len(xs):
            raise ValueError("pontos da escala repetidos")
        if t == "banda":
            v, r = float(esc["verde"]), float(esc["vermelho"])
            m = float(esc.get("mid", (v + r) / 2))
            if not (min(v, r) < m < max(v, r)):
                raise ValueError("midpoint fora da banda amarela")
        else:
            ys = [p[1] for p in pts]
            if ys != [0, 50, 100, 100, 50, 0]:
                raise ValueError("escala em U mal ordenada")
    elif t == "log":
        if not 0 < float(esc["min"]) < float(esc["max"]):
            raise ValueError("escala log exige 0 < min < max")
    elif t == "categorico":
        if not esc.get("mapa"):
            raise ValueError("escala categórica sem mapa")
    elif t == "por_grupo":
        for g, sub in esc["grupos"].items():
            validar_escala({"tipo": "banda", **sub})
    else:
        raise ValueError(f"tipo de escala desconhecido: {t}")


def _interp(x: float, pts: list[tuple[float, float]]) -> float:
    if x <= pts[0][0]:
        return pts[0][1]
    if x >= pts[-1][0]:
        return pts[-1][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    raise AssertionError("inalcançável")


def pontuar(valor, esc: dict, grupo: str | None = None) -> float:
    """Score 0–100 de um valor. `grupo` só é usado nas escalas por_grupo."""
    t = esc["tipo"]
    if t in ("banda", "u"):
        return _interp(float(valor), _pontos(esc))
    if t == "log":
        x = max(float(valor), 1e-12)
        lo, hi = float(esc["min"]), float(esc["max"])
        s = 100 * (math.log(x) - math.log(lo)) / (math.log(hi) - math.log(lo))
        return min(100.0, max(0.0, s))
    if t == "categorico":
        mapa = {str(k).strip().lower(): float(v) for k, v in esc["mapa"].items()}
        chave = str(valor).strip().lower()
        if chave not in mapa:
            raise ValueError(f"valor categórico desconhecido {valor!r}; aceites: {sorted(mapa)}")
        return mapa[chave]
    if t == "por_grupo":
        if grupo not in esc["grupos"]:
            raise ValueError(f"grupo {grupo!r} sem thresholds")
        return pontuar(valor, {"tipo": "banda", **esc["grupos"][grupo]})
    raise ValueError(f"tipo de escala desconhecido: {t}")


def limiar_vermelho(esc: dict, grupo: str | None = None) -> float | None:
    if esc["tipo"] == "banda":
        return float(esc["vermelho"])
    if esc["tipo"] == "por_grupo":
        return float(esc["grupos"][grupo]["vermelho"])
    return None
