"""Descarga das séries das APIs públicas, com cache local (pasto cache/)."""
from __future__ import annotations

import json
import pathlib
import time
import urllib.parse
import urllib.request

WB = "https://api.worldbank.org/v2"
IMF = "https://www.imf.org/external/datamapper/api/v1"
OWID = "https://ourworldindata.org/grapher"
ILO = "https://rplumber.ilo.org/data/indicator/"      # ILOSTAT (OIT), v7.8
UA = "Mozilla/5.0 (compatible; raio-x-paises/1.0)"


def _get_json(url: str, tentativas: int = 4):
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception as e:  # rede ou resposta inválida: tentar outra vez com espera crescente
            if i == tentativas - 1:
                raise RuntimeError(f"Falha ao baixar {url}: {e}") from e
            time.sleep(2 ** i)


def url_serie(serie: dict, anos: tuple[int, int]) -> str:
    if serie["fonte"] == "wb":
        q = {"format": "json", "per_page": 20000, "date": f"{anos[0]}:{anos[1]}"}
        if serie.get("source"):
            q["source"] = serie["source"]
        return f"{WB}/country/all/indicator/{serie['codigo']}?{urllib.parse.urlencode(q)}"
    if serie["fonte"] == "imf":
        return f"{IMF}/{serie['codigo']}"
    if serie["fonte"] == "owid":
        return f"{OWID}/{serie['codigo']}.csv?v=1&csvType=full&useColumnShortNames=true"
    if serie["fonte"] == "ilo":
        return f"{ILO}?{urllib.parse.urlencode({'id': serie['codigo'], 'format': '.csv'})}"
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


def _baixar_owid(serie: dict, anos) -> dict:
    """Gráfico do Our World in Data em CSV (colunas entity, code, year, <coluna>). Valores de texto
    (ex.: tipo de regime) convertem-se pelo `mapa` da série; agregados regionais (OWID_*) ficam de fora."""
    import csv
    import io
    url = url_serie(serie, anos)
    for i in range(4):
        try:
            pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; raio-x-paises/1.0)"})
            with urllib.request.urlopen(pedido, timeout=120) as r:
                texto = r.read().decode("utf-8")
            break
        except Exception as e:
            if i == 3:
                raise RuntimeError(f"Falha ao baixar {url}: {e}") from e
            time.sleep(2 ** i)
    mapa = serie.get("mapa")
    saida: dict[str, dict[int, float]] = {}
    for linha in csv.DictReader(io.StringIO(texto)):
        if serie.get("colunas"):             # média das colunas com dado (ex.: as capacidades do SPAR da OMS)
            if not serie.get("_prefixo_ok"):
                cols = [c for c in linha if any(c.startswith(p) for p in serie["colunas"])]
                serie = {**serie, "_cols": cols, "_prefixo_ok": True}
            vals = [float(linha[c]) for c in serie["_cols"] if linha.get(c) not in (None, "")]
            linha["_media"] = str(sum(vals) / len(vals)) if len(vals) >= serie.get("minimo_colunas", 1) else ""
            serie["coluna"] = "_media"
        iso, ano, v = linha.get("code") or "", linha.get("year") or "", linha.get(serie["coluna"])
        iso = {"OWID_KOS": "XKX"}.get(iso, iso)
        if len(iso) != 3 or not ano.lstrip("-").isdigit() or v in (None, ""):
            continue
        if not anos[0] <= int(ano) <= anos[1]:
            continue
        if mapa is not None:
            if v not in mapa:
                continue
            v = mapa[v]
        saida.setdefault(iso, {})[int(ano)] = float(v)
    return saida


def _baixar_ilo(serie: dict, anos) -> dict:
    """Indicador do ILOSTAT em CSV (ref_area, time, obs_value e colunas de classificação). `filtro` escolhe as
    linhas (ex.: sexo total e dólares PPP); se houver mais de uma fonte no mesmo ano, fica a mediana."""
    import csv
    import io
    import statistics
    url = url_serie(serie, anos)
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                texto = r.read().decode("utf-8")
            break
        except Exception as e:
            if i == 3:
                raise RuntimeError(f"Falha ao baixar {url}: {e}") from e
            time.sleep(2 ** i)
    if texto.lstrip().startswith("{"):
        raise RuntimeError(f"Resposta inesperada do ILOSTAT para {serie['codigo']}: {texto[:200]}")
    filtro = serie.get("filtro") or {}
    vals: dict[str, dict[int, list]] = {}
    for linha in csv.DictReader(io.StringIO(texto)):
        if any(linha.get(k) != v for k, v in filtro.items()):
            continue
        iso, ano, v = linha.get("ref_area") or "", linha.get("time") or "", linha.get("obs_value")
        if len(iso) != 3 or not ano.isdigit() or v in (None, "") or not anos[0] <= int(ano) <= anos[1]:
            continue
        vals.setdefault(iso, {}).setdefault(int(ano), []).append(float(v))
    return {iso: {a: statistics.median(vs) for a, vs in s.items()} for iso, s in vals.items()}


def chave(serie: dict) -> str:
    desde = f"_desde{serie['desde']}" if serie.get("desde") else ""     # série com histórico mais longo
    col = ""
    if serie["fonte"] == "owid":         # o mesmo gráfico pode ter várias colunas (ex.: importações e exportações)
        import hashlib
        col = "_" + hashlib.sha1(str(serie.get("coluna") or serie.get("colunas")).encode()).hexdigest()[:8]
    if serie["fonte"] == "ilo":          # o mesmo indicador com filtros diferentes (sexo, moeda)
        import hashlib
        col = "_" + hashlib.sha1(str(sorted((serie.get("filtro") or {}).items())).encode()).hexdigest()[:8]
    return f"{serie['fonte']}_{serie.get('source', '')}_{serie['codigo']}{desde}{col}".replace("/", "_")


def baixar_serie(serie: dict, anos, cache: pathlib.Path, forcar: bool = False) -> dict:
    """Série {ISO3: {ano: valor}}; usa o cache se existir."""
    f = cache / f"{chave(serie)}.json"
    if f.exists() and not forcar:
        bruto = json.loads(f.read_text())
        return {iso: {int(a): v for a, v in s.items()} for iso, s in bruto.items()}
    if serie.get("desde"):
        anos = (serie["desde"], anos[1])
    dados = {"wb": _baixar_wb, "imf": _baixar_imf, "owid": _baixar_owid, "ilo": _baixar_ilo}[serie["fonte"]](serie, anos)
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
    for spec in [*fontes["indicadores"].values(), *(fontes.get("auxiliares") or {}).values(),
                 *(fontes.get("outros") or {}).values()]:
        alt = spec.get("alternativa")
        for s in [*(spec["series"].values() if "series" in spec else [spec]),
                  *((alt["series"].values() if "series" in alt else [alt]) if alt else [])]:
            k = chave(s)
            if k not in vistas:
                vistas.add(k)
                lista.append(s)
    return lista
