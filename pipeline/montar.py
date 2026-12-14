"""Montagem dos arquivos de entrada do motor, por país e ano de referência."""
from __future__ import annotations

import datetime as dt
import math
import statistics

from .baixar import chave, url_serie

NOMES_FONTE = {"wb": "Banco Mundial WDI", "imf": "FMI", "wgi": "Banco Mundial WGI", "owid": "Our World in Data",
               "ilo": "OIT (ILOSTAT)"}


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


def _percentagem(s):
    """Parte em % do total (v7.9: refugiados com origem no país em % da população)."""
    p, tot = s["parte"], s["total"]
    return {t: p[t] / tot[t] * 100 for t in p if t in tot and tot[t]}


def _imprensa_vdem(s):
    """v8.1: liberdade de imprensa (0–100, 100 = mais livre) = 50 + 15 × média de três medidas V-Dem (escala de
    especialistas, cerca de −3 a +3): censura do governo aos meios, assédio a jornalistas e autocensura."""
    c, a, sc = s["censura"], s["assedio"], s["autocensura"]
    return {t: max(0.0, min(100.0, 50 + 15 * (c[t] + a[t] + sc[t]) / 3)) for t in c if t in a and t in sc}


# Conversão da pontuação RSF (0 = mais livre) para a escala acima, por regressão nos anos 2013–2021 em que há os
# dois dados (1529 pares, correlação −0,86). Só usada onde o V-Dem não cobre o país.
RSF_PARA_VDEM = (95.9, -1.066)


def _rsf_para_vdem(s):
    a, b = RSF_PARA_VDEM
    return {t: max(0.0, min(100.0, a + b * v)) for t, v in s["rsf"].items()}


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
    """Completa a série atual com a histórica (escalada pelo rácio no 1.º ano comum) nos anos faltando,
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


MIN_ANOS_EMP = 10


def _emp(s):
    """Exchange Market Pressure (Eichengreen, Rose e Wyplosz, versão anual sem juros):
    EMP = %Δ câmbio (moeda local por USD; + = depreciação) − w × %Δ reservas, com w = dp(Δcâmbio)/dp(Δreservas).
    O resultado vem em desvios-padrão face à história do próprio país até t−1 (sem informação futura)."""
    e, r = s["cambio"], s["reservas"]
    de = {t: (e[t] / e[t - 1] - 1) * 100 for t in e if t - 1 in e and e[t - 1]}
    dr = {t: (r[t] / r[t - 1] - 1) * 100 for t in r if t - 1 in r and r[t - 1]}
    anos = sorted(set(de) & set(dr))
    out = {}
    for t in anos:
        hist = [a for a in anos if t - 20 <= a < t]
        if len(hist) < MIN_ANOS_EMP:
            continue
        sd_e, sd_r = statistics.pstdev([de[a] for a in hist]), statistics.pstdev([dr[a] for a in hist])
        if not sd_e or not sd_r:
            continue
        w = sd_e / sd_r
        emp = {a: de[a] - w * dr[a] for a in hist + [t]}
        m, sd = statistics.mean(emp[a] for a in hist), statistics.pstdev([emp[a] for a in hist])
        if sd:
            out[t] = (emp[t] - m) / sd
    return out


def _dep_cereais(s):
    """Razão de dependência de importação de cereais (FAO): importações / (produção + importações − exportações).

    Exportadores líquidos (exportações > importações): importações / (produção + importações). Nos grandes
    exportadores as exportações de um ano civil incluem stocks da colheita anterior e o consumo aparente fica
    perto de zero, o que inflacionava o rácio (Ucrânia 2024: 22% em vez de ~1%; revisão de 2026)."""
    p, m, x = s["producao"], s["importacoes"], s["exportacoes"]
    out = {}
    for t in m:
        if t not in p or t not in x:
            continue
        den = p[t] + m[t] if x[t] > m[t] else p[t] + m[t] - x[t]
        if den > 0:
            out[t] = max(0.0, min(100.0, m[t] / den * 100))
    return out


def _soma(s):
    partes = list(s.values())
    return {t: sum(p[t] for p in partes) for t in partes[0] if all(t in p for p in partes)}


DERIVADOS = {"dep_cereais": _dep_cereais, "emp": _emp, "soma": _soma, "credit_gap": _credit_gap, "reer_desvio": _reer_desvio, "juros_receita": _juros_receita, "ied_liquido": _ied_liquido,
             "crescimento": _crescimento, "migracao": _migracao, "percentagem": _percentagem,
             "imprensa_vdem": _imprensa_vdem, "rsf_para_vdem": _rsf_para_vdem}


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


# ---------------------------------------------------------------- correções manuais aos dados (revisão de 2026)

CHAVE_CORRECOES = "__correcoes__"
ACOES = {"anular", "valor", "aviso"}


def aplicar_correcoes(finais: dict, correcoes: list[dict]) -> dict:
    """Aplica dados/correcoes.yaml às séries finais (em todas as versões e anos, backtest incluído).

    - anular: apaga os valores do intervalo de anos (erro da fonte); o país usa o último valor anterior,
      se ainda estiver dentro da janela de idade, ou fica sem o indicador.
    - valor: substitui o valor (com a fonte da correção).
    - aviso: mantém o valor e mostra o aviso no site (dado oficial duvidoso, sem alternativa confiável).
    Guarda as correções em finais[CHAVE_CORRECOES] para o site as mostrar."""
    registro = finais.setdefault(CHAVE_CORRECOES, {})
    for c in correcoes or []:
        acao = c.get("acao")
        if acao not in ACOES:
            raise ValueError(f"correção com ação desconhecida {acao!r}: {c}")
        de, ate = (int(c["ano"]), int(c["ano"])) if "ano" in c else (int(c["anos"][0]), int(c["anos"][1]))
        paises = c["pais"] if isinstance(c["pais"], list) else [c["pais"]]
        for pais, ind in [(p, i) for p in paises for i in (c.get("indicadores") or [c["indicador"]])]:
            if ind not in finais:
                raise ValueError(f"correção para indicador desconhecido {ind!r}")
            serie = finais[ind].setdefault(pais, {})
            if acao == "anular":
                for a in [a for a in serie if de <= a <= ate]:
                    del serie[a]
                texto = f"Valores de {de}{'' if de == ate else f'–{ate}'} anulados na revisão de dados: {c['motivo']}"
            elif acao == "valor":
                serie[de] = float(c["valor"])
                texto = f"Valor corrigido manualmente: {c['motivo']}" + (f" (fonte: {c['fonte']})" if c.get("fonte") else "")
            else:
                texto = f"Aviso: {c['motivo']}"
            registro.setdefault((pais, ind), []).append(
                {"acao": acao, "de": de, "ate": ate, "motivo": c["motivo"], "texto": texto})
    return finais


def calcular_finais(fontes: dict, brutos: dict, isos: set[str], correcoes: list[dict] | None = None) -> dict:
    """Séries finais de todos os indicadores, com as correções manuais aplicadas."""
    finais = {ind: series_do_indicador(spec, brutos, isos) for ind, spec in fontes["indicadores"].items()}
    finais[CHAVE_ALTERNATIVAS] = {ind: series_do_indicador(spec["alternativa"], brutos, isos)
                                  for ind, spec in fontes["indicadores"].items()
                                  if spec.get("alternativa") and all(
                                      chave(s) in brutos for s in (spec["alternativa"]["series"].values()
                                                                   if "series" in spec["alternativa"]
                                                                   else [spec["alternativa"]]))}
    aplicar_correcoes(finais, correcoes or [])
    finais[CHAVE_QUOTA_FX] = quota_divida_externa(fontes, brutos, finais.get("divida_publica") or {})
    finais[CHAVE_OUTROS] = {ind: series_do_indicador(spec, brutos, isos) for ind, spec in (fontes.get("outros") or {}).items()
                            if all(chave(x) in brutos for x in (spec["series"].values() if "series" in spec else [spec]))}
    return finais


CHAVE_OUTROS = "__outros__"
CHAVE_ALTERNATIVAS = "__alternativas__"     # v7.6: fonte de recurso de um indicador (`alternativa` em fontes.yaml)
IDADE_MAX_OUTROS = 6        # “outros dados” mais antigos do que isto não se mostram


def outros_dados(iso: str, ano_ref: int, finais: dict, fontes: dict) -> dict:
    """Dados de contexto do país (não entram na nota): o valor mais recente até ao ano de referência."""
    out = {}
    for ind, spec in (fontes.get("outros") or {}).items():
        serie = (finais.get(CHAVE_OUTROS) or {}).get(ind, {}).get(iso) or {}
        anos = [a for a, v in serie.items() if ano_ref - IDADE_MAX_OUTROS <= a <= ano_ref and v is not None
                and math.isfinite(v)]
        if anos and serie[max(anos)] >= spec.get("minimo", -math.inf):     # `minimo`: valor implausível, não se mostra
            fonte, url = _descricao_fonte(spec)
            out[ind] = {"valor": round(serie[max(anos)], 4), "ano": max(anos), "fonte": fonte, "url": url}
    return out


CHAVE_QUOTA_FX = "__quota_divida_externa__"


def quota_divida_externa(fontes: dict, brutos: dict, divida_publica: dict) -> dict:
    """{ISO3: {ano: %}} da dívida pública que é externa (IDS ÷ PIB em USD ÷ dívida pública/PIB do FMI).
    Aproximação da dívida em moeda estrangeira: nos países de renda baixa e média quase toda a dívida
    externa do Estado é em moeda estrangeira. Vazio se as séries auxiliares não estiverem no cache."""
    aux = fontes.get("auxiliares") or {}
    if "divida_externa_publica_usd" not in aux or chave(aux["divida_externa_publica_usd"]) not in brutos:
        return {}
    ext, pib = brutos[chave(aux["divida_externa_publica_usd"])], brutos[chave(aux["pib_usd"])]
    out = {}
    for iso, s in ext.items():
        for t, v in s.items():
            y, d = pib.get(iso, {}).get(t), divida_publica.get(iso, {}).get(t)
            if v and y and d:
                out.setdefault(iso, {})[t] = v / y * 100 / d * 100
    return out


def aplicar_regras_divida(paises: list[dict], entradas: list[dict], finais: dict, fontes: dict, eventos: dict,
                          cfg: dict) -> None:
    """Regras da v7.2 sobre o grupo de dívida pública de cada país.

    - `grupos_divida_paises`: grupo de limiares próprio para uma lista de países (ex.: UEMOA e CEMAC, cujo
      critério de convergência é 70% do PIB).
    - `divida_fx_auto`: marca a dívida como predominantemente em moeda estrangeira quando a dívida pública
      externa é ≥ `limiar`% da dívida pública (dado com até `idade_max` anos), salvo perfis com moeda de reserva
      ou sem moeda própria (P1, P2), as exclusões de fontes.yaml e as declarações de dados/eventos.yaml."""
    grupos = {iso: g for g, lista in (cfg.get("grupos_divida_paises") or {}).items() for iso in lista}
    auto = cfg.get("divida_fx_auto") or {}
    ajustes = fontes.get("divida_fx") or {}
    quota = finais.get(CHAVE_QUOTA_FX) or {}
    for m, ent in zip(paises, entradas):
        iso, ano = m["iso3"], ent["ano_referencia"]
        if iso in grupos:
            ent["grupo_divida"] = grupos[iso]
        if not auto:
            continue
        ev = (eventos.get(iso) or {}).get(ano) or {}
        if "divida_predominante_fx" in ev or {"P1", "P2"} & set(ent["perfis"]):
            continue
        if iso in (ajustes.get("excluir") or {}):
            continue
        if iso in (ajustes.get("incluir") or {}):
            ent["divida_predominante_fx"] = True
            ent["nota_divida_fx"] = ajustes["incluir"][iso]
            continue
        s = quota.get(iso) or {}
        anos = [a for a in s if ano - int(auto.get("idade_max", 3)) <= a <= ano]
        if anos and s[max(anos)] >= float(auto["limiar"]):
            ent["divida_predominante_fx"] = True
            ent["nota_divida_fx"] = (f"dívida pública externa = {min(s[max(anos)], 100):.0f}% da dívida pública "
                                     f"({max(anos)}; Banco Mundial IDS e FMI)")


def _descricao_fonte(spec: dict) -> tuple[str, str]:
    series = list(spec["series"].values()) if "series" in spec else [spec]
    partes, urls = [], []
    for s in series:
        nome = ("Banco Mundial WGI" if s.get("source") == 3
                else s.get("nome_fonte") or spec.get("nome_fonte") or NOMES_FONTE[s["fonte"]])
        partes.append(f"{nome} ({s['codigo']})")
        urls.append(f"https://ourworldindata.org/grapher/{s['codigo']}" if s["fonte"] == "owid"
                    else "https://ilostat.ilo.org/data/" if s["fonte"] == "ilo"
                    else url_serie(s, (2000, dt.date.today().year)))
    return "; ".join(dict.fromkeys(partes)), urls[0]      # sem repetir a mesma fonte (várias colunas do mesmo gráfico)


def perfis_de(iso: str, fontes: dict) -> list[str]:
    p = [k for k, lista in fontes["perfis"].items() if iso in lista]
    return p or ["P4"]


def _anos_validos(serie: dict, ano_ref: int) -> list[int]:
    return [a for a, v in serie.items() if a <= ano_ref and v is not None and math.isfinite(v)]


def montar_pais(pais_meta: dict, ano_ref: int, finais: dict, fontes: dict, eventos: dict,
                alternativas=()) -> dict:
    """`alternativas`: indicadores em que esta versão do método aceita a fonte de recurso (v7.6). Usa-se quando a
    fonte principal não tem dado ou o seu último dado é pelo menos 2 anos mais antigo do que o da alternativa."""
    iso = pais_meta["iso3"]
    hoje = dt.date.today().isoformat()
    dados = {}
    for ind, spec in fontes["indicadores"].items():
        serie = finais[ind].get(iso) or {}
        anos = _anos_validos(serie, ano_ref)
        if ind in alternativas and spec.get("alternativa"):
            alt = (finais.get(CHAVE_ALTERNATIVAS) or {}).get(ind, {}).get(iso) or {}
            anos_alt = _anos_validos(alt, ano_ref)
            if anos_alt and (not anos or max(anos_alt) >= max(anos) + 2):
                serie, anos, spec = alt, anos_alt, {**spec["alternativa"], "tipo": "substituicao"}
        if not anos:
            continue
        ano = max(anos)
        tipo = spec.get("tipo", "observado")
        fontes_usadas = list(spec["series"].values()) if "series" in spec else [spec]
        if any(s["fonte"] == "imf" for s in fontes_usadas) and ano >= fontes["projecao_desde"]:
            tipo = "projecao"
        if spec.get("projecao_desde") and ano >= spec["projecao_desde"]:     # demografia: projeções da ONU
            tipo = "projecao"
        fonte, url = _descricao_fonte(spec)
        e = {"valor": round(serie[ano], 4), "tipo": tipo, "ano": ano, "fonte": fonte, "url": url, "acesso": hoje}
        if ano - 5 in serie:
            e["valor_5a"] = round(serie[ano - 5], 4)
        if spec.get("nota"):
            e["nota"] = spec["nota"]
        for c in (finais.get(CHAVE_CORRECOES) or {}).get((iso, ind), []):
            if c["acao"] == "anular" and ano >= c["de"]:
                continue                    # a anulação é antiga em relação ao dado usado: não se aplica a este ano
            if c["acao"] == "anular" or c["de"] <= ano <= c["ate"]:
                e["correcao"] = c["texto"]
                e["nota"] = "; ".join(x for x in (e.get("nota"), c["texto"]) if x)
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
    if outros := outros_dados(iso, ano_ref, finais, fontes):
        entrada["outros"] = outros          # contexto para o site; o motor não os lê
    if entrada["racionamento_divisas"] is None:
        entrada.pop("racionamento_divisas")
    return entrada


# ---------------------------------------------------------------- imputação conservadora (v6.9)

def _folhas_cfg(cfg: dict) -> dict:
    out = {}
    for b in cfg["blocos"].values():
        for lid, linha in b["indicadores"].items():
            for fid, folha in (linha["sub"].items() if "sub" in linha else [(lid, linha)]):
                out[fid] = folha
    return out


def imputar(metas: list[dict], entradas: list[dict], cfg: dict) -> None:
    """Preenche indicadores faltando com um valor prudente dos países parecidos (config `imputacao`).

    Dadores: países com dado dentro da janela, da mesma região e grupo de renda (pelo menos
    `minimo_dadores`); se não houver que cheguem, do mesmo grupo de renda em todo o mundo.
    Valor: o do doador no percentil `percentil` do *score* (25 = pior quartil) — quem não publica
    não fica com uma nota média de graça. Entra como Triangulado (perde metade do peso no fit share)."""
    imp = cfg.get("imputacao") or {}
    if not imp.get("ativo"):
        return
    from motor.escalas import pontuar
    folhas = _folhas_cfg(cfg)
    minimo, pct = int(imp.get("minimo_dadores", 3)), float(imp.get("percentil", 25))
    for ind in imp["indicadores"]:
        folha = folhas.get(ind)
        if folha is None:
            continue
        janela = cfg["janelas"][folha["janela"]]

        def fresco(e, ent):
            return (e is not None and e.get("valor") is not None and e.get("tipo") not in ("excluido", "triangulado")
                    and e.get("ano") is not None and ent["ano_referencia"] - int(e["ano"]) <= janela)

        dadores = []
        for m, ent in zip(metas, entradas):
            e = ent["dados"].get(ind)
            if fresco(e, ent):
                try:
                    sc = pontuar(e["valor"], folha["escala"], "emergente")
                except Exception:
                    continue
                dadores.append((m["regiao"], ent["grupo_rendimento"], sc, e["valor"]))
        for m, ent in zip(metas, entradas):
            if fresco(ent["dados"].get(ind), ent):
                continue
            grupo = [d for d in dadores if d[0] == m["regiao"] and d[1] == ent["grupo_rendimento"]]
            onde = "mesma região e renda"
            if len(grupo) < minimo:
                grupo, onde = [d for d in dadores if d[1] == ent["grupo_rendimento"]], "mesmo grupo de renda"
            if len(grupo) < minimo:
                continue
            grupo.sort(key=lambda d: d[2])
            k = min(len(grupo) - 1, int(round(pct / 100 * (len(grupo) - 1))))
            # Empates no score (escala saturada, ex.: pobreza acima do limiar vermelho vale sempre 0): o score é o
            # mesmo, mas o valor mostrado seria o de um doador qualquer, às vezes o extremo do mundo. Usa-se a
            # mediana dos valores empatados.
            empatados = sorted(d[3] for d in grupo if d[2] == grupo[k][2])
            valor = empatados[(len(empatados) - 1) // 2]
            antigo = ent["dados"].get(ind)
            ent["dados"][ind] = {
                "valor": round(valor, 4), "tipo": "triangulado", "ano": ent["ano_referencia"],
                "fonte": f"Imputação prudente: percentil {pct:g} de {len(grupo)} países ({onde})",
                "nota": "Sem dado recente: valor estimado a partir de países parecidos" + _ultimo_proprio(antigo),
                "imputado": True,
            }
            try:   # o dado próprio antigo era pior do que a estimativa? (só informação; não entra na nota)
                if antigo and isinstance(antigo.get("valor"), (int, float)) and \
                        pontuar(antigo["valor"], folha["escala"], "emergente") < grupo[k][2] - 5:
                    ent["dados"][ind]["proprio_pior"] = True
            except Exception:
                pass


def _ultimo_proprio(antigo: dict | None) -> str:
    """Último dado do próprio país, fora da janela de idade, mostrado ao lado do valor estimado (não entra na nota):
    o Malaui tinha 75,4% de pobreza em 2019 e a estimativa pelos vizinhos dá 42%."""
    if not antigo or not antigo.get("ano"):
        return ""
    v = antigo.get("valor")
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        txt = f"{v:,.2f}".rstrip("0").rstrip(".").replace(",", " ").replace(".", ",")
        return f" (último dado do próprio país: {txt} em {antigo['ano']}, antigo demais para a nota)"
    return f" (último dado próprio: {antigo['ano']})"


def montar_ano(paises: list[dict], ano_ref: int, finais: dict, fontes: dict, eventos: dict, cfg: dict) -> list[dict]:
    """Entradas de todos os países num ano, já com a imputação da configuração aplicada."""
    alt = set(cfg.get("usar_alternativas") or [])
    entradas = [montar_pais(m, ano_ref, finais, fontes, eventos, alt) for m in paises]
    for ent in entradas:          # dados que esta versão do método ainda não usava (reprodutibilidade)
        for ind in cfg.get("ignorar_dados") or []:
            ent["dados"].pop(ind, None)
    imputar(paises, entradas, cfg)
    aplicar_regras_divida(paises, entradas, finais, fontes, eventos, cfg)
    return entradas
