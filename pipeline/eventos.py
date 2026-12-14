"""Base de eventos: defaults soberanos, conflitos armados, crises bancárias e cambiais.

Fontes:
- Defaults: Base de Dados de Defaults Soberanos BoC–BoE (Bank of Canada / Bank of England), edição 2025.
- Conflitos: UCDP/PRIO Armed Conflict Dataset, versão 26.1 (Universidade de Uppsala).
- Crises bancárias: Laeven e Valencia (2018), “Systemic Banking Crises Revisited”, FMI WP/18/206, Tabela 1
  do anexo (cobre até 2017); transcrita em dados/fontes_eventos/.
- Crises cambiais: calculadas com a taxa de câmbio oficial do Banco Mundial (PA.NUS.FCRF), definição de
  Laeven–Valencia: depreciação ≥ 30% face ao dólar e ≥ 10 p.p. acima da do ano anterior.

Regras de tradução para os vetos do método (provisórias, a rever pelo autor):
- default (aciona o veto): calote a credores privados externos (obrigações e empréstimos em moeda
  estrangeira, outros privados) ≥ 0,5% do PIB, ou atrasados ao FMI > 0.
- a rever (não aciona o veto; fica uma nota para o analista): calote total (sem atrasados internos)
  ≥ 1% do PIB só a credores oficiais ou em moeda local. A base BoC–BoE conta como calote algumas
  renegociações oficiais (ex.: extensões de prazo dos empréstimos europeus a Portugal e à Irlanda em 2013).
- Montantes residuais (ex.: obrigações chinesas anteriores a 1949, holdouts) não contam.
- conflito: intensidade 2 no UCDP (≥ 1.000 mortes em combate no ano) no território do país = “guerra”;
  intensidade 1 = “baixa_intensidade” (alerta). Conflitos extra-sistêmicos não contam. O critério de
  controle territorial não está nas fontes e fica para o analista. Governos que combatem em coligação fora do
  seu território (ex.: EUA e Reino Unido no Iêmen) ficam com `conflito_externo`, que é só informativo.
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import pathlib
import urllib.request
import zipfile

URL_BOC = "https://www.bankofcanada.ca/wp-content/uploads/2025/10/BoC-BoE-Database-2025.xlsx"
URL_UCDP = "https://ucdp.uu.se/downloads/ucdpprio/ucdp-prio-acd-261-csv.zip"
SERIE_CAMBIO = {"fonte": "wb", "codigo": "PA.NUS.FCRF"}
SERIE_PIB = {"fonte": "wb", "codigo": "NY.GDP.MKTP.CD"}

PRIVADOS = {"FC bank loans", "FC bonds", "Other private creditors"}
LIMIAR_PIB = 1.0          # % do PIB: calote total que vai para revisão
LIMIAR_PRIVADO = 0.5      # % do PIB: calote a credores privados externos que aciona o veto
LIMIAR_FMI = 0.05         # % do PIB: atrasos ao FMI abaixo disto são de calendário, não calote (Brasil 2006: 0,004%)

# Nomes das fontes que não coincidem com os do Banco Mundial
ALIASES = {
    "bahamas": "BHS", "bosnia & herzegovina": "BIH", "rep. of congo (brazzaville)": "COG",
    "dem. rep. of congo (kinshasa)": "COD", "côte d’ivoire": "CIV", "curaçao": "CUW", "egypt": "EGY",
    "the gambia": "GMB", "iran": "IRN", "korea, democratic people's republic of (north)": "PRK", "laos": "LAO",
    "micronesia": "FSM", "nauru": "NRU", "puerto rico": "PRI", "st. kitts & nevis": "KNA",
    "são tomé and príncipe": "STP", "sint maarten": "SXM", "somalia": "SOM", "eswatini (swaziland)": "SWZ",
    "syria": "SYR", "trinidad & tobago": "TTO", "turkey": "TUR", "ussr/russian federation": "RUS",
    "venezuela": "VEN", "vietnam": "VNM", "west bank & gaza": "PSE", "yemen": "YEM", "yugoslavia": "SRB",
    # UCDP
    "cambodia (kampuchea)": "KHM", "congo": "COG", "dr congo (zaire)": "COD", "ivory coast": "CIV",
    "kyrgyzstan": "KGZ", "myanmar (burma)": "MMR", "russia (soviet union)": "RUS",
    "united states of america": "USA", "yemen (north yemen)": "YEM", "bosnia-herzegovina": "BIH",
    "gambia": "GMB", "madagascar (malagasy)": "MDG", "north korea": "PRK", "serbia (yugoslavia)": "SRB",
    "south korea": "KOR", "zimbabwe (rhodesia)": "ZWE",
}


def _iso(nome: str, nomes_wb: dict) -> str | None:
    k = nome.strip().lower()
    return ALIASES.get(k) or nomes_wb.get(k)


def baixar(url: str, destino: pathlib.Path, forcar=False) -> pathlib.Path:
    if not destino.exists() or forcar:
        destino.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=180) as r:
            destino.write_bytes(r.read())
    return destino


# ---------------------------------------------------------------- defaults (BoC–BoE)

def ler_defaults(xlsx: pathlib.Path, nomes_wb: dict) -> tuple[dict, list[str]]:
    """{ISO3: {ano: {credor: US$ mil}}} e lista de nomes sem correspondência."""
    import openpyxl
    ws = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)["2025 in Progress"]
    linhas = list(ws.iter_rows(values_only=True))
    anos = {i: int(str(h).rstrip("p")) for i, h in enumerate(linhas[0]) if h and str(h).rstrip("p").isdigit()}
    out, sem, iso, em_b = {}, [], None, False
    for r in linhas:
        if r[2] and str(r[2]).startswith("B. Sovereign Debt"):
            em_b = True
            continue
        if not em_b:
            continue
        if isinstance(r[1], int) and r[2]:
            iso = _iso(r[2], nomes_wb)
            if iso is None:
                sem.append(r[2].strip())
            continue
        if iso and r[2] and str(r[2]).strip().startswith("- "):
            credor = str(r[2]).strip()[2:].strip()
            for i, a in anos.items():
                v = r[i]
                if isinstance(v, (int, float)) and v > 0:
                    out.setdefault(iso, {}).setdefault(a, {})[credor] = float(v)
        elif r[2] and not str(r[2]).strip().startswith("- ") and not isinstance(r[1], int):
            iso = None if str(r[2]).startswith(("FC --", "LC --", "p --")) else iso
    return out, sem


def avaliar_default(credores: dict, pib_usd: float | None) -> tuple[str | None, str]:
    """(estado, nota): estado “default” aciona o veto; nota descreve casos a rever."""
    if not credores:
        return None, ""
    pct = lambda v: v * 1e6 / pib_usd * 100
    if credores.get("IMF", 0) > 0:
        if not pib_usd or pct(credores["IMF"]) >= LIMIAR_FMI:
            return "default", "atrasados ao FMI"
        return None, (f"A REVER: atrasos ao FMI de {pct(credores['IMF']):.3f}% do PIB (BoC–BoE), abaixo de "
                      f"{LIMIAR_FMI}%; sem veto automático")
    if not pib_usd:
        return None, ""
    privado = pct(sum(v for c, v in credores.items() if c in PRIVADOS))
    total = pct(sum(v for c, v in credores.items() if c != "Domestic arrears"))
    if privado >= LIMIAR_PRIVADO:
        return "default", f"credores privados externos: {privado:.1f}% do PIB"
    if total >= LIMIAR_PIB:
        return None, f"A REVER: calote oficial/moeda local de {total:.1f}% do PIB (BoC–BoE); sem veto automático"
    return None, ""


PIB_IDADE_MAX = 5


def pib_recente(serie: dict, ano: int) -> float | None:
    """PIB em USD do ano, ou o último conhecido até PIB_IDADE_MAX anos antes (Cuba, Eritreia: o Banco Mundial
    deixou de publicar; sem isto o calote não era avaliado). Um PIB antigo tende a ser maior do que o
    atual em USD nestes casos, por isso o rácio fica conservador."""
    for a in range(ano, ano - PIB_IDADE_MAX - 1, -1):
        if serie.get(a):
            return serie[a]
    return None


def estado_default(credores: dict, pib_usd: float | None) -> str | None:
    return avaliar_default(credores, pib_usd)[0]


def nova_crise_default(atual: dict, anterior: dict, pib_usd, pib_ant) -> bool:
    """Início ou agravamento de um default (alvo do backtest): entrada em default, obrigações em
    calote que não existiam no ano anterior, ou subida ≥ 2 p.p. do PIB do calote privado."""
    if not estado_default(atual, pib_usd):
        return False
    if not estado_default(anterior, pib_ant):
        return True
    if atual.get("FC bonds", 0) > 0 and anterior.get("FC bonds", 0) <= 0:
        return True
    if pib_usd and pib_ant:
        priv = lambda c, y: sum(v for k, v in c.items() if k in PRIVADOS) * 1e6 / y * 100
        return priv(atual, pib_usd) - priv(anterior, pib_ant) >= 2
    return False


# ---------------------------------------------------------------- conflitos (UCDP)

def ler_conflitos(zip_path: pathlib.Path, nomes_wb: dict) -> tuple[dict, list[str], dict]:
    zf = zipfile.ZipFile(zip_path)
    nome = next(n for n in zf.namelist() if n.endswith(".csv"))
    out, sem, externos = {}, set(), {}
    for r in csv.DictReader(io.TextIOWrapper(zf.open(nome), encoding="utf-8")):
        if r["type_of_conflict"] == "1":          # extra-sistêmico
            continue
        ano, inten = int(r["year"]), int(r["intensity_level"])
        novo = "guerra" if inten == 2 else "baixa_intensidade"
        fora = {_iso(n, nomes_wb) for n in governos_fora(r)}
        for loc in r["location"].split(","):
            iso = _iso(loc, nomes_wb)
            if iso is None:
                sem.add(loc.strip())
                continue
            destino = externos if iso in fora else out
            if destino.setdefault(iso, {}).get(ano) != "guerra":
                destino[iso][ano] = novo
    return out, sorted(sem), externos


def governos_fora(r: dict) -> set[str]:
    """Governos que combatem fora do seu território num conflito interestatal (revisão de 2026).

    No UCDP/PRIO, `location` de um conflito interestatal lista os territórios de TODOS os governos envolvidos,
    mesmo quando só se combate num deles. Quando um dos lados é uma coligação de dois ou mais governos
    (ex.: EUA e Reino Unido contra os Houthis no Iêmen, 2024–2025), a coligação está a intervir no
    estrangeiro: esses países ficam com “conflito no estrangeiro” e não com conflito no seu território."""
    if r.get("type_of_conflict") != "2":
        return set()
    lados = [x for x in (r.get("side_a", ""), r.get("side_b", "")) if x.count("Government of") >= 2]
    return {n.replace("Government of", "").strip() for lado in lados for n in lado.split(",")}


# ---------------------------------------------------------------- crises

def crises_bancarias(csv_path: pathlib.Path) -> dict:
    out = {}
    with open(csv_path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["iso3"], set()).add(int(r["ano_inicio"]))
    return out


# Ano de entrada no euro: a série PA.NUS.FCRF muda de unidade (moeda nacional → euro) e cria
# um falso salto de “depreciação” (Chipre e Malta 2008, Letônia 2014).
ADESAO_EURO = {"SVN": 2007, "CYP": 2008, "MLT": 2008, "SVK": 2009, "EST": 2011, "LVA": 2014, "LTU": 2015, "HRV": 2023,
               "BGR": 2026}


def crises_cambiais(cambio: dict) -> dict:
    out = {}
    for iso, s in cambio.items():
        dep = {t: (s[t] / s[t - 1] - 1) * 100 for t in s
               if t - 1 in s and s[t - 1] and t != ADESAO_EURO.get(iso)}
        for t, d in dep.items():
            if d >= 30 and (t - 1 not in dep or d - dep[t - 1] >= 10):
                out.setdefault(iso, set()).add(t)
    return out


# ---------------------------------------------------------------- base consolidada

def construir(raiz: pathlib.Path, cache: pathlib.Path, paises: list[dict], baixar_serie, anos=None,
              forcar=False) -> dict:
    """Base de eventos até ao ano atual, inclusive. Nos anos depois da última edição de cada fonte repete-se o
    último estado conhecido, com uma nota “estado de AAAA (última edição …)” para o analista confirmar."""
    anos = anos or (2000, dt.date.today().year)
    nomes_wb = {p["nome"].lower(): p["iso3"] for p in paises}
    isos = {p["iso3"] for p in paises}
    boc = baixar(URL_BOC, cache / "eventos" / "boc-boe-2025.xlsx", forcar)
    ucdp = baixar(URL_UCDP, cache / "eventos" / "ucdp-prio-acd-261.zip", forcar)
    pib = baixar_serie(SERIE_PIB, anos, cache, forcar)
    cambio = baixar_serie(SERIE_CAMBIO, anos, cache, forcar)

    defaults, sem_boc = ler_defaults(boc, nomes_wb)
    conflitos, sem_ucdp, externos = ler_conflitos(ucdp, nomes_wb)
    bancarias = crises_bancarias(raiz / "dados" / "fontes_eventos" / "crises_bancarias_laeven_valencia_2018.csv")
    cambiais = crises_cambiais({k: v for k, v in cambio.items() if k in isos})
    ultimo_boc = max(a for s in defaults.values() for a in s)
    ultimo_ucdp = max(a for s in conflitos.values() for a in s)

    eventos, crises = {}, []
    for iso in sorted(isos):
        for ano in range(max(anos[0], 2000), anos[1] + 1):
            e = {}
            # default: usa o último ano da edição BoC para os anos seguintes, declarado na nota
            ano_boc = min(ano, ultimo_boc)
            cred = defaults.get(iso, {}).get(ano_boc, {})
            y = pib.get(iso, {})
            d, nota = avaliar_default(cred, pib_recente(y, ano_boc))
            e["default"] = d or "nenhum"
            notas = [nota] if nota else []
            if ano > ultimo_boc:
                notas.append(f"estado de {ultimo_boc} (última edição BoC–BoE)")
            if notas:
                e["nota_default"] = "; ".join(notas)
            ano_ucdp = min(ano, ultimo_ucdp)
            e["conflito"] = conflitos.get(iso, {}).get(ano_ucdp, "nenhum")
            if ano_ucdp in externos.get(iso, {}):
                e["conflito_externo"] = externos[iso][ano_ucdp]
            if ano > ultimo_ucdp:
                e["nota_conflito"] = f"estado de {ultimo_ucdp} (última edição UCDP)"
            if ano <= 2017:
                e["crise_bancaria"] = ano in bancarias.get(iso, set())
            eventos.setdefault(iso, {})[ano] = e
            if anos[0] < ano <= ultimo_boc and nova_crise_default(   # o 1.º ano é censurado à esquerda
                    cred, defaults.get(iso, {}).get(ano - 1, {}), pib_recente(y, ano), pib_recente(y, ano - 1)):
                # episódio novo: não conta agravamentos a menos de 3 anos do último início registrado
                if not any(c[0] == iso and c[2] == "default" and ano - c[1] < 3 for c in crises):
                    crises.append((iso, ano, "default"))
            if ano in bancarias.get(iso, set()):
                crises.append((iso, ano, "bancaria"))
            if ano in cambiais.get(iso, set()):
                crises.append((iso, ano, "cambial"))
    return {"eventos": eventos, "crises": crises, "sem_correspondencia": {"boc": sem_boc, "ucdp": sem_ucdp},
            "cobertura": {"defaults_ate": ultimo_boc, "conflitos_ate": ultimo_ucdp, "bancarias_ate": 2017}}


# ---------------------------------------------------------------- declarações manuais

# Famílias de eventos que uma declaração manual pode prolongar: (chave do evento, chave da nota)
FAMILIAS = (("default", "nota_default"), ("conflito", "nota_conflito"))
# Declarações sem fonte automática: valem para os anos seguintes até haver uma declaração nova.
PERSISTENTES = ("teste_funcionalidade",)


def juntar_eventos(auto: dict, manual: dict) -> dict:
    """Eventos automáticos com as declarações manuais por cima.

    A declaração de um ano vale para esse ano e, enquanto a fonte automática não tiver uma edição nova, também
    para os anos seguintes (o automático repete o último estado conhecido, com “última edição” na nota). Sem isto,
    um default resolvido e declarado em 2025 voltava a aparecer em 2026."""
    for iso, anos in manual.items():
        for ano, ev in (anos or {}).items():
            auto.setdefault(iso, {}).setdefault(int(ano), {}).update(ev or {})
    for iso, anos in manual.items():
        declarados = sorted(int(a) for a in (anos or {}))
        for ano, ev in (auto.get(iso) or {}).items():
            if not isinstance(ano, int) or ano in declarados:
                continue
            for chave, nota in FAMILIAS:
                if "última edição" not in str(ev.get(nota, "")):
                    continue
                anteriores = [a for a in declarados if a < ano and chave in (manual[iso].get(a) or manual[iso].get(str(a)) or {})]
                if anteriores:
                    d = manual[iso].get(anteriores[-1]) or manual[iso].get(str(anteriores[-1]))
                    ev[chave] = d[chave]
                    ev[nota] = f"{d.get(nota) or 'declarado'} (declaração de {anteriores[-1]}, mantida até haver dados novos)"
            for chave in PERSISTENTES:
                if chave in ev:
                    continue
                anteriores = [a for a in declarados if a < ano and chave in (manual[iso].get(a) or manual[iso].get(str(a)) or {})]
                if anteriores:
                    d = manual[iso].get(anteriores[-1]) or manual[iso].get(str(anteriores[-1]))
                    ev[chave] = d[chave]
    return auto
