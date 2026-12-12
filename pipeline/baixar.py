"""Descarga das séries das APIs públicas, com cache local (pasta cache/)."""
from __future__ import annotations

import json
import pathlib
import time
import urllib.parse
import urllib.request

WB = "https://api.worldbank.org/v2"
IMF = "https://www.imf.org/external/datamapper/api/v1"


def _get_json(url: str, tentativas: int = 4):
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception as e:  # rede ou resposta inválida: tentar outra vez com espera crescente
            if i == tentativas - 1:
                raise RuntimeError(f"Falha a descarregar {url}: {e}") from e
            time.sleep(2 ** i)


def url_serie(serie: dict, anos: tuple[int, int]) -> str:
    if serie["fonte"] == "wb":
        q = {"format": "json", "per_page": 20000, "date": f"{anos[0]}:{anos[1]}"}
        if serie.get("source"):
            q["source"] = serie["source"]
        return f"{WB}/country/all/indicator/{serie['codigo']}?{urllib.parse.urlencode(q)}"
    if serie["fonte"] == "imf":
        return f"{IMF}/{serie['codigo']}"
    raise ValueError(f"fonte desconhecida: {serie['fonte']}")


def _baixar_wb(serie: dict, anos) -> dict:
    url = url_serie(serie, anos)
    saida: dict[str, dict[int, float]] = {}
    pagina, paginas = 1, 1
    while pagina <= paginas:
        d = _get_json(url + f"&page={pagina}")
        if not isinstance(d, list) or len(d) < 2 or d[1] is None:
            raise RuntimeError(f"Resposta inesperada para {serie['codigo']}: {str(d)[:200]}")
        paginas = int(d[0]["pages"])
        for linha in d[1]:
            iso, ano, v = linha.get("countryiso3code"), linha.get("date"), linha.get("value")
            if iso and v is not None and str(ano).isdigit():
                saida.setdefault(iso, {})[int(ano)] = float(v)
        pagina += 1
    return saida


def _baixar_imf(serie: dict, anos) -> dict:
    d = _get_json(url_serie(serie, anos))
    valores = (d.get("values") or {}).get(serie["codigo"]) or {}
    return {iso: {int(a): float(v) for a, v in s.items() if v is not None and anos[0] <= int(a) <= anos[1]}
            for iso, s in valores.items()}


def chave(serie: dict) -> str:
    desde = f"_desde{serie['desde']}" if serie.get("desde") else ""     # série com histórico mais longo
    return f"{serie['fonte']}_{serie.get('source', '')}_{serie['codigo']}{desde}".replace("/", "_")


def baixar_serie(serie: dict, anos, cache: pathlib.Path, forcar: bool = False) -> dict:
    """Série {ISO3: {ano: valor}}; usa a cache se existir."""
    f = cache / f"{chave(serie)}.json"
    if f.exists() and not forcar:
        bruto = json.loads(f.read_text())
        return {iso: {int(a): v for a, v in s.items()} for iso, s in bruto.items()}
    if serie.get("desde"):
        anos = (serie["desde"], anos[1])
    dados = _baixar_wb(serie, anos) if serie["fonte"] == "wb" else _baixar_imf(serie, anos)
    cache.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(dados))
    return dados


def baixar_paises(cache: pathlib.Path, forcar: bool = False) -> list[dict]:
    """Metadados dos países do Banco Mundial (sem agregados regionais)."""
    f = cache / "paises.json"
    if f.exists() and not forcar:
        return json.loads(f.read_text())
    d = _get_json(f"{WB}/country?format=json&per_page=400")
    paises = [{"iso3": c["id"], "nome": c["name"], "regiao": c["region"]["value"].strip(),
               "rendimento": c["incomeLevel"]["id"], "emprestimo": c["lendingType"]["id"]}
              for c in d[1] if c["region"]["id"] != "NA"]
    cache.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(paises, ensure_ascii=False))
    return paises


def series_necessarias(fontes: dict) -> list[dict]:
    vistas, lista = set(), []
    for spec in fontes["indicadores"].values():
        for s in (spec["series"].values() if "series" in spec else [spec]):
            k = chave(s)
            if k not in vistas:
                vistas.add(k)
                lista.append(s)
    return lista
