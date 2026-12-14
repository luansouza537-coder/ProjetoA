"""Gera dados/mapa_mundo.json (contornos SVG dos países, projeção Equal Earth) a partir do world-atlas.

Uso único (o resultado fica no repositório):
    npm pack world-atlas@2.0.2 i18n-iso-countries@7.11.0   # e descomprimir
    python -m pipeline.mapa <countries-110m.json> <codes.json>

Fonte: Natural Earth 1:110m (domínio público), via world-atlas.
"""
from __future__ import annotations

import json
import math
import pathlib
import sys

A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
M = math.sqrt(3) / 2
POR_NOME = {"Kosovo": "XKX", "Somaliland": "SOM", "N. Cyprus": "CYP"}   # sem código numérico no Natural Earth


def equal_earth(lon: float, lat: float) -> tuple[float, float]:
    lam, phi = math.radians(lon), math.radians(lat)
    t = math.asin(M * math.sin(phi))
    t2, t6 = t * t, t ** 6
    x = lam * math.cos(t) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
    y = t * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x, y


def equal_earth_inversa(x: float, y: float) -> tuple[float, float]:
    """(lat, lon) em graus a partir das coordenadas Equal Earth (em radianos, como devolvidas por equal_earth)."""
    t = y
    for _ in range(20):                        # Newton: a latitude paramétrica não tem fórmula fechada
        t2, t6 = t * t, t ** 6
        f = t * (A1 + A2 * t2 + t6 * (A3 + A4 * t2)) - y
        t -= f / (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2))
    t2, t6 = t * t, t ** 6
    lam = M * x * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)) / math.cos(t)
    return math.degrees(math.asin(math.sin(t) / M)), math.degrees(lam)


def descodificar_arcos(topo: dict) -> list[list[tuple[float, float]]]:
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    arcos = []
    for arco in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arco:
            x += dx
            y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcos.append(pts)
    return arcos


def anel(indices, arcos):
    pts = []
    for i in indices:
        a = arcos[i] if i >= 0 else arcos[~i][::-1]
        pts.extend(a if not pts else a[1:])
    return pts


def gerar(topo_path: pathlib.Path, codes_path: pathlib.Path) -> dict:
    topo = json.loads(topo_path.read_text())
    num_iso3 = {int(c[2]): c[1] for c in json.loads(codes_path.read_text())}
    arcos = descodificar_arcos(topo)
    esc = 160                                     # unidades SVG por radiano
    caminhos: dict[str, list[str]] = {}
    xs, ys = [], []
    for g in topo["objects"]["countries"]["geometries"]:
        nome = g.get("properties", {}).get("name", "")
        iso = POR_NOME.get(nome) or (num_iso3.get(int(g["id"])) if str(g.get("id", "")).isdigit() else None)
        if not iso or iso == "ATA" or g["type"] not in ("Polygon", "MultiPolygon"):
            continue
        poligonos = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        d = []
        for pol in poligonos:
            for r in pol:
                coords = anel(r, arcos)
                # anéis que atravessam o antimeridiano (Rússia, Fiji): encostar ao lado onde está a maior parte
                if any(abs(a[0] - b[0]) > 180 for a, b in zip(coords, coords[1:])):
                    lado = 180 if sum(1 for lon, _ in coords if lon > 0) >= len(coords) / 2 else -180
                    coords = [(lado if (lon > 0) != (lado > 0) else lon, lat) for lon, lat in coords]
                pts = [equal_earth(lon, lat) for lon, lat in coords]
                pts = [(round(x * esc, 1), round(-y * esc, 1)) for x, y in pts]
                xs += [p[0] for p in pts]
                ys += [p[1] for p in pts]
                d.append("M" + "L".join(f"{x:g},{y:g}" for x, y in pts) + "Z")
        caminhos.setdefault(iso, []).extend(d)
    x0, y0 = math.floor(min(xs)), math.floor(min(ys))
    return {"viewBox": f"{x0} {y0} {math.ceil(max(xs)) - x0} {math.ceil(max(ys)) - y0}",
            "paises": {k: "".join(v) for k, v in sorted(caminhos.items())},
            "fonte": "Natural Earth 1:110m (domínio público), via world-atlas 2.0.2; projeção Equal Earth"}


if __name__ == "__main__":
    raiz = pathlib.Path(__file__).resolve().parent.parent
    out = gerar(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
    (raiz / "dados" / "mapa_mundo.json").write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(len(out["paises"]), "países ·", out["viewBox"])
