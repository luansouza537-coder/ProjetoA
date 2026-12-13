"""Motor de cálculo do Sistema de Análise de País (Passos 2 a 6)."""
from __future__ import annotations

import copy
import random
import statistics
from dataclasses import dataclass, field

from .escalas import pontuar
from .vetos import CLASSES, EVENTOS_DEFAULT, aplicar_escada, avaliar_vetos, estado_funcional

TIPOS = {"observado", "metodo", "substituicao", "projecao", "triangulado", "excluido", "nao_aplicavel"}
GRAVIDADE = {"observado": 0, "metodo": 1, "substituicao": 2, "projecao": 3, "triangulado": 3}

# Derivados por método: o próprio sistema define a fórmula (sem penalização se as entradas forem observadas).
DERIVADOS = {
    "juros_reais": (["taxa_politica", "inflacao_ipc"], lambda d: d["taxa_politica"] - d["inflacao_ipc"]),
    "reservas_meses": (["reservas_brutas", "importacoes_bs"], lambda d: d["reservas_brutas"] / (d["importacoes_bs"] / 12)),
    "basic_balance": (["conta_corrente", "ied_liquido"], lambda d: d["conta_corrente"] + d["ied_liquido"]),
}

RATINGS = {
    "AAA": 21, "AA+": 20, "AA": 19, "AA-": 18, "A+": 17, "A": 16, "A-": 15,
    "BBB+": 14, "BBB": 13, "BBB-": 12, "BB+": 11, "BB": 10, "BB-": 9,
    "B+": 8, "B": 7, "B-": 6, "CCC+": 5, "CCC": 4, "CCC-": 3, "CC": 2, "C": 1, "D": 0, "SD": 0, "RD": 0,
}


@dataclass
class Folha:
    id: str
    nome: str
    bloco: str
    linha: str
    peso_sub: float
    peso_global: float
    escala: dict
    janela: str
    estado: str = "excluido"   # ok | excluido | na
    tipo: str | None = None
    valor: object = None
    valor_5a: object = None
    score: float | None = None
    score_5a: float | None = None
    ano: int | None = None
    fonte: str | None = None
    url: str | None = None
    motivo: str = ""
    avisos: list = field(default_factory=list)


@dataclass
class Linha:
    id: str
    nome: str
    peso: float
    folhas: list


@dataclass
class Bloco:
    id: str
    nome: str
    peso: float
    grupo: str           # robustez | coesao | longo_prazo
    linhas: list


# ---------------------------------------------------------------- Passo 1 — contexto

def contexto(pais: dict, cfg: dict) -> dict:
    perfis = pais.get("perfis") or ["P4"]
    for p in perfis:
        if p not in cfg["perfis"]:
            raise ValueError(f"Perfil desconhecido: {p}")
    grupo = pais.get("grupo_divida")
    if grupo is None:
        if "P1" in perfis:
            grupo = "avancada"
        elif pais.get("grupo_rendimento") in ("alto", "medio_alto"):
            grupo = "emergente"
        else:
            grupo = "fronteira"
    na = set()
    for p in perfis:
        na |= set(cfg["perfis"][p].get("nao_aplicavel", []))
    if pais.get("acesso_mercado"):
        na |= set(cfg.get("acesso_mercado", {}).get("nao_aplicavel", []))
    return {
        "perfis": perfis,
        "grupo_divida": grupo,
        "divida_fx": bool(pais.get("divida_predominante_fx", False)),
        "acesso_mercado": bool(pais.get("acesso_mercado", False)),
        "nao_aplicavel": na,
        "ano_ref": int(pais["ano_referencia"]),
    }


# ---------------------------------------------------------------- Passo 2 — dados

def _entrada(dados: dict, fid: str):
    e = dados.get(fid)
    if e is None:
        return None
    if not isinstance(e, dict):
        e = {"valor": e}
    return e


def _avaliar_folha(f: Folha, item: dict, cfg: dict, pais: dict, ctx: dict) -> None:
    dados = pais.get("dados", {}) or {}
    e = _entrada(dados, f.id)

    if f.id in ctx["nao_aplicavel"]:
        f.estado, f.motivo = "na", "Não aplicável pelo perfil"
        return
    if item.get("estado") == "pendente":
        f.estado, f.motivo = "na", "Definição pendente (fora do denominador)"
        return
    if e is not None and e.get("tipo") == "nao_aplicavel":
        f.estado, f.motivo = "na", e.get("nota") or "Declarado não aplicável"
        return

    # Derivado por método, calculado pelo motor a partir das entradas
    if (e is None or e.get("valor") is None) and item.get("derivado"):
        entradas, formula = DERIVADOS[item["derivado"]]
        partes = {k: _entrada(dados, k) for k in entradas}
        falta = [k for k, v in partes.items() if v is None or v.get("valor") is None or v.get("tipo") == "excluido"]
        if falta:
            f.estado, f.motivo = "excluido", f"Derivado sem entradas: {', '.join(falta)}"
            return
        tipos = [p.get("tipo", "observado") for p in partes.values()]
        pior = max(tipos, key=lambda t: GRAVIDADE.get(t, 0))
        e = {
            "valor": formula({k: float(v["valor"]) for k, v in partes.items()}),
            "tipo": "metodo" if pior == "observado" else pior,
            "ano": min(int(p["ano"]) for p in partes.values()) if all(p.get("ano") for p in partes.values()) else None,
            "fonte": "; ".join(f"{k}: {p.get('fonte')}" for k, p in partes.items()) if all(p.get("fonte") for p in partes.values()) else None,
        }
        if all(p.get("valor_5a") is not None for p in partes.values()):
            e["valor_5a"] = formula({k: float(v["valor_5a"]) for k, v in partes.items()})

    if e is None or e.get("valor") is None:
        if item.get("opcional"):
            f.estado, f.motivo = "na", "Opcional sem dados (fora do denominador)"
        else:
            f.estado, f.motivo = "excluido", "Sem dados"
        return

    tipo = e.get("tipo", "observado")
    if tipo not in TIPOS:
        raise ValueError(f"{f.id}: tipo desconhecido {tipo!r}")
    f.tipo, f.valor, f.ano, f.fonte, f.url = tipo, e["valor"], e.get("ano"), e.get("fonte"), e.get("url")
    f.valor_5a = e.get("valor_5a")
    if e.get("nota"):
        f.avisos.append(e["nota"])

    if tipo == "excluido":
        f.estado, f.motivo = "excluido", e.get("nota") or "Declarado excluído"
        return
    if not f.fonte:
        f.estado, f.motivo = "excluido", "Sem fonte"
        return
    if f.ano is None:
        f.estado, f.motivo = "excluido", "Sem ano do dado"
        return
    idade = ctx["ano_ref"] - int(f.ano)
    janela = cfg["janelas"][f.janela]
    if idade > janela:
        f.estado, f.motivo = "excluido", f"Fora da janela de idade ({idade} anos > {janela})"
        return
    if f.janela == "periodico" and idade > cfg["periodico_antigo_apos"]:
        f.avisos.append(f"Antigo ({idade} anos)")
    sub = e.get("subgrupos")
    if sub:
        lo, hi = min(map(float, sub)), max(map(float, sub))
        if not lo <= float(f.valor) <= hi:
            f.estado, f.motivo = "excluido", f"Incoerente com os subgrupos [{lo}, {hi}]"
            return

    grupo = "fx" if ctx["divida_fx"] else ctx["grupo_divida"]
    valor = 5 if f.id == "ituc" and str(f.valor).strip() == "5+" else f.valor
    f.score = pontuar(valor, f.escala, grupo)
    if f.valor_5a is not None:
        v5 = 5 if f.id == "ituc" and str(f.valor_5a).strip() == "5+" else f.valor_5a
        f.score_5a = pontuar(v5, f.escala, grupo)
    f.estado = "ok"
    if f.id in (cfg.get("pior_com_default") or []) and \
            str((pais.get("eventos") or {}).get("default", "")).lower() in EVENTOS_DEFAULT:
        # v7.2: em incumprimento, o que o país paga já não mede o peso da dívida (deixou de pagar parte dela)
        f.score = 0.0
        if f.score_5a is not None:   # tendência neutra: sem isto a nota mínima contava também como deterioração
            f.score_5a = 0.0
        f.motivo = "País em incumprimento: o valor pago não reflete as obrigações; nota mínima (v7.2)"


def preparar(pais: dict, cfg: dict) -> tuple[list[Bloco], dict]:
    ctx = contexto(pais, cfg)
    blocos: list[Bloco] = []
    for bid, b in cfg["blocos"].items():
        linhas = []
        for lid, item in b["indicadores"].items():
            subs = item["sub"] if "sub" in item else {lid: item}
            folhas = []
            for fid, s in subs.items():
                peso_sub = float(s["peso"]) if "sub" in item else 100.0
                f = Folha(fid, s["nome"], bid, lid, peso_sub,
                          float(b["peso"]) * float(item["peso"]) / 100 * peso_sub / 100,
                          s["escala"], s["janela"])
                _avaliar_folha(f, {**item, **s} if "sub" in item else item, cfg, pais, ctx)
                folhas.append(f)
            linhas.append(Linha(lid, item["nome"], float(item["peso"]), folhas))
        blocos.append(Bloco(bid, b["nome"], float(b["peso"]), "robustez", linhas))

    if cfg.get("construto") == "duplo":
        co = cfg["coesao"]
        for bl in blocos:
            if bl.id in co["blocos"]:
                bl.grupo = "coesao"
        e = next(bl for bl in blocos if bl.id == "E")
        mover = [l for l in e.linhas if l.id in co["linhas_E"]]
        ficar = [l for l in e.linhas if l.id not in co["linhas_E"]]
        peso_mov = sum(l.peso for l in mover)
        blocos.append(Bloco("EN", "Normativos sociais (de E)", e.peso * peso_mov / 100, "coesao", mover))
        e.peso, e.linhas = e.peso * (100 - peso_mov) / 100, ficar
    # blocos reportados como sinal de longo prazo: não entram no score que classifica
    for bl in blocos:
        if bl.id in (cfg.get("longo_prazo") or {}).get("blocos", []):
            bl.grupo = "longo_prazo"
    return blocos, ctx


# ---------------------------------------------------------------- Passos 3, 4 e 6 — agregação

def _score_bloco(bl: Bloco, scores: dict) -> tuple[float | None, float | None]:
    num = den = cob_num = cob_den = 0.0
    for l in bl.linhas:
        aplic = [f for f in l.folhas if f.estado != "na"]
        if not aplic:
            continue
        w_ap = sum(f.peso_sub for f in aplic)
        pres = [f for f in aplic if scores.get(f.id) is not None]
        w_pr = sum(f.peso_sub for f in pres)
        cob_den += l.peso
        cob_num += l.peso * w_pr / w_ap
        if pres:
            num += l.peso * sum(f.peso_sub * scores[f.id] for f in pres) / w_pr
            den += l.peso
    if cob_den == 0:
        return None, None            # bloco sem indicadores aplicáveis
    return (num / den if den else None), cob_num / cob_den


def trajetoria(bl: Bloco, cfg: dict) -> tuple[float, str]:
    t = cfg["trajetoria"]
    aplic = [f for l in bl.linhas for f in l.folhas if f.estado != "na"]
    com_serie = [f for f in aplic if f.estado == "ok" and f.score_5a is not None]
    if not aplic or len(com_serie) < t["serie_minima"] * len(aplic):
        return 1.0, f"série de 5 anos em {len(com_serie)}/{len(aplic)} indicadores — ×1,00 declarado"
    var = [f.score - f.score_5a for f in com_serie if not (f.score == 100 and f.score_5a == 100)]
    if not var:
        return 1.0, "todos os indicadores com série estão nos 100 — estável"
    if len(var) < t.get("variacoes_minimas", 1):
        return 1.0, f"só {len(var)} variação(ões) válida(s) (< {t['variacoes_minimas']}) — ×1,00 declarado"
    m = statistics.mean(var)
    if m > t["limiar_pontos"]:
        return t["melhorar"], f"melhorando ({m:+.1f} pontos)".replace(".", ",")
    if m < -t["limiar_pontos"]:
        return t["deteriorar"], f"deteriorando ({m:+.1f} pontos)".replace(".", ",")
    return 1.0, f"estável ({m:+.1f} pontos)".replace(".", ",")


def agregar(blocos: list[Bloco], cfg: dict, pais: dict, mult: dict, grupo: str,
            preencher: float | None = None, scores: dict | None = None) -> dict:
    """Pipeline (1)–(6): interpolação → bloco → racionamento → trajetória → truncamento → composto."""
    if scores is None:
        scores = {}
        for bl in blocos:
            for l in bl.linhas:
                for f in l.folhas:
                    if f.estado == "ok":
                        scores[f.id] = f.score
                    elif f.estado == "excluido" and preencher is not None:
                        scores[f.id] = preencher
    rac = cfg["racionamento_divisas"]
    res = {}
    num = den = 0.0
    for bl in blocos:
        if bl.grupo != grupo:
            continue
        bruto, cob = _score_bloco(bl, scores)
        if cob is None:
            continue
        ajust = bruto
        if ajust is not None:
            if bl.id == "B" and rac["modo"] == "penalizacao" and pais.get("racionamento_divisas"):
                ajust -= rac["pontos"]
            ajust = min(100.0, max(0.0, ajust * mult.get(bl.id, 1.0)))
            enc = cfg.get("encolher_blocos") or {}
            if enc.get("ativo") and cob < enc["cobertura"] and ajust > enc["alvo"]:   # só para baixo (prudência)
                # v7.5: área com poucos dados puxada para o valor neutro, em proporção ao que falta
                ajust = enc["alvo"] + (ajust - enc["alvo"]) * cob / enc["cobertura"]
            num += bl.peso * cob * ajust
            den += bl.peso * cob
        res[bl.id] = {"bruto": bruto, "cobertura": cob, "ajustado": ajust}
    return {"blocos": res, "composto": num / den if den else None}


def fit_share(blocos: list[Bloco], cfg: dict, grupo: str) -> tuple[float, bool]:
    pen = cfg["fit_share"]["penalizacao"]
    tot = perda = 0.0
    bonus = False
    for bl in blocos:
        if bl.grupo != grupo:
            continue
        for l in bl.linhas:
            for f in l.folhas:
                if f.estado == "na":
                    continue
                tot += f.peso_global
                p = pen["excluido"] if f.estado == "excluido" else pen[f.tipo]
                if f.tipo == "substituicao" and f.id in (cfg.get("substitutos_equivalentes") or []):
                    p = pen.get("equivalente", 0.0)     # v8.0: substituto que mede o mesmo (só muda a unidade ou a fonte)
                perda += f.peso_global * p
                if f.estado == "ok" and f.tipo in cfg["fit_share"]["bonus_incerteza_tipos"]:
                    bonus = True
    return (100 * (1 - perda / tot) if tot else 0.0), bonus


def incerteza(fs: float, bonus: bool, cfg: dict) -> float | None:
    for minimo, w in cfg["fit_share"]["incerteza"]:
        if fs >= minimo:
            return w + (cfg["fit_share"]["bonus_incerteza"] if bonus else 0)
    return None


# ---------------------------------------------------------------- contágio (4.5)

def _rating(r) -> float | None:
    if r is None:
        return None
    if isinstance(r, (list, tuple)):
        vals = [_rating(x) for x in r]
        vals = [v for v in vals if v is not None]
        return statistics.median(vals) if vals else None
    return RATINGS.get(str(r).strip().upper())


def contagio(pais: dict, cfg: dict) -> dict:
    c = cfg["contagio"]
    parceiros = (pais.get("contagio") or {}).get("parceiros") or []
    uteis = []
    for p in parceiros:
        nota = _rating(p.get("rating"))
        if nota is None or p.get("emp_dp") is None or not p.get("peso"):
            continue
        uteis.append((float(p["peso"]), max(0.0, min(1.0, float(p["emp_dp"]) / 4)), nota / 21))
    if len(uteis) < c["parceiros_minimos"]:
        return {"icr": None, "penalizacao": 0, "nota": f"ICR não calculado ({len(uteis)} parceiros utilizáveis < {c['parceiros_minimos']}); sem penalização"}
    w = sum(u[0] for u in uteis)
    emp = sum(u[0] * u[1] for u in uteis) / w
    rat = sum(u[0] * u[2] for u in uteis) / w
    icr = 0.5 * emp + 0.5 * (1 - rat)
    pen = c["penalizacao"] if icr > c["limiar_icr"] else 0
    return {"icr": icr, "penalizacao": pen, "nota": f"{len(uteis)} parceiros; EMP_norm {emp:.2f}; Rating_norm {rat:.2f}".replace(".", ",")}


# ---------------------------------------------------------------- classificação

def classe_de(score: float, cfg: dict) -> int:
    cortes = cfg["classes"]
    for i in range(len(CLASSES) - 1, -1, -1):
        if score >= cortes[CLASSES[i]]:
            return i
    return 0


def _teto_dados(fit_share: float | None, cfg: dict) -> tuple[int, str]:
    """v7.5: sem dados suficientes não se pode concluir que o país está nas melhores classes."""
    idx, notas = len(CLASSES) - 1, []
    if fit_share is None:
        return idx, ""
    for t in cfg.get("teto_dados") or []:
        if fit_share < t["fit_share_min"]:
            i = CLASSES.index(t["teto"])
            if i < idx:
                idx = i
                notas = [f"teto {t['teto']} (dados: fit share {fit_share:.0f}% < {t['fit_share_min']}%)"]
    return idx, "; ".join(notas)


def teto_por_blocos(res_blocos: dict, cfg: dict, fit_share: float | None = None) -> tuple[int, str]:
    tetos = [_teto_blocos_criticos(res_blocos, cfg), _teto_instituicoes(res_blocos, cfg), _teto_dados(fit_share, cfg)]
    idx = min(t[0] for t in tetos)
    return idx, "; ".join(t[1] for t in tetos if t[1])


def _teto_instituicoes(res_blocos: dict, cfg: dict) -> tuple[int, str]:
    """v6.8: instituições muito fracas limitam a classe (um país sem Estado de direito não é «Forte»).
    v6.9: aceita uma lista de regras (ex.: também o bloco de liberdades)."""
    regras = cfg.get("teto_instituicoes") or {}
    if isinstance(regras, dict):
        regras = [regras]
    idx, notas = len(CLASSES) - 1, []
    for t in regras:
        b = t.get("bloco")
        if not t.get("ativo") or b not in res_blocos:
            continue
        r = res_blocos[b]
        if (r["ajustado"] is not None and r["cobertura"] >= cfg["cobertura_minima"]["cobertura_bloco"]
                and r["ajustado"] < t["limiar"]):
            i = CLASSES.index(t["teto"])
            notas.append(f"teto {t['teto']} ({t.get('motivo', 'instituições')}: {b} < {t['limiar']})")
            idx = min(idx, i)
    return idx, "; ".join(notas)


def _teto_blocos_criticos(res_blocos: dict, cfg: dict) -> tuple[int, str]:
    t = cfg["teto_bloco_critico"]
    if not t["ativo"]:
        return len(CLASSES) - 1, ""
    criticos = [b for b in t["blocos"]
                if b in res_blocos and res_blocos[b]["ajustado"] is not None
                and res_blocos[b]["cobertura"] >= cfg["cobertura_minima"]["cobertura_bloco"]
                and res_blocos[b]["ajustado"] < t["limiar"]]
    if len(criticos) >= 2:
        return CLASSES.index(t["dois_blocos"]), f"teto {t['dois_blocos']} (blocos críticos: {', '.join(criticos)})"
    if len(criticos) == 1:
        return CLASSES.index(t["um_bloco"]), f"teto {t['um_bloco']} (bloco crítico: {criticos[0]})"
    return len(CLASSES) - 1, ""


def classificar(score: float, res_blocos: dict, n_macro: int, n_exist: int, estado: str, cfg: dict,
                fit_share: float | None = None) -> list[dict]:
    base = classe_de(score, cfg)
    teto, nota_teto = teto_por_blocos(res_blocos, cfg, fit_share)
    apos_teto = min(base, teto)
    saida = []
    for idx, etiqueta in aplicar_escada(apos_teto, n_macro, n_exist, estado):
        saida.append({"base": CLASSES[base], "apos_teto": CLASSES[apos_teto], "teto": nota_teto,
                      "final": CLASSES[idx], "indice": idx, "etiqueta": etiqueta})
    return saida


# ---------------------------------------------------------------- análise completa

def analisar(pais: dict, cfg: dict) -> dict:
    pais = copy.deepcopy(pais)
    blocos, ctx = preparar(pais, cfg)
    folhas = {f.id: f for bl in blocos for l in bl.linhas for f in l.folhas}

    mult, traj = {}, {}
    for bl in blocos:
        mult[bl.id], traj[bl.id] = trajetoria(bl, cfg)

    icr = contagio(pais, cfg)
    pen = icr["penalizacao"]

    def final(c):
        return None if c is None else max(0.0, c - pen)

    central = agregar(blocos, cfg, pais, mult, "robustez")
    minimo = agregar(blocos, cfg, pais, mult, "robustez", preencher=0.0)
    maximo = agregar(blocos, cfg, pais, mult, "robustez", preencher=100.0)
    score, smin, smax = final(central["composto"]), final(minimo["composto"]), final(maximo["composto"])

    fs, bonus = fit_share(blocos, cfg, "robustez")
    w = incerteza(fs, bonus, cfg)

    cm = cfg["cobertura_minima"]
    com_dados = [b for b, r in central["blocos"].items() if r["cobertura"] >= cm["cobertura_bloco"]]
    cobertura_ok = len(com_dados) >= cm["blocos"] and any(b in com_dados for b in cm["pelo_menos_um_de"])
    sem_macro = bool(cm.get("pelo_menos_um_macro")) and not any(b in com_dados for b in cm["pelo_menos_um_macro"])
    cobertura_ok = cobertura_ok and not sem_macro

    vetos = avaliar_vetos(pais, folhas, cfg, ctx)
    ativos = [v for v in vetos if v["estado"] == "acionado"]
    n_macro = sum(v["categoria"] == "macro" for v in ativos)
    n_exist = sum(v["categoria"] == "existencial" for v in ativos)
    precisa_teste = any(v["categoria"] == "existencial" and v["id"] in cfg["teste_funcionalidade_para"] for v in ativos)
    estado = estado_funcional(pais) if precisa_teste else "funcional"

    pendentes = [v for v in vetos if v.get("por_declarar")]
    regra = cfg.get("vetos_por_declarar", {})
    bloqueio = [v for v in pendentes if regra.get(v["categoria"]) == "bloquear"]
    dados_insuf = score is None or fs < cfg["fit_share"]["limiar_condicional"] or not cobertura_ok
    condicional = dados_insuf or bool(bloqueio)
    motivos = []
    if dados_insuf:
        motivos.append("dados insuficientes" + (" (sem dados económicos centrais)" if sem_macro else ""))
    if bloqueio:
        motivos.append("eventos de veto por declarar")
    resultado = {
        "versao": cfg["versao"],
        "pais": pais.get("pais"),
        "ano_referencia": ctx["ano_ref"],
        "contexto": ctx,
        "blocos": blocos,
        "trajetoria": traj,
        "multiplicadores": mult,
        "central": central,
        "contagio": icr,
        "score": score,
        "score_min": smin,
        "score_max": smax,
        "fit_share": fs,
        "incerteza": w,
        "cobertura_ok": cobertura_ok,
        "blocos_com_dados": com_dados,
        "vetos": vetos,
        "n_macro": n_macro,
        "n_exist": n_exist,
        "estado_funcional": estado if precisa_teste else None,
        "condicional": condicional,
        "motivo_condicional": " e ".join(motivos),
        "vetos_por_declarar": [v["nome"] for v in pendentes],
        "vetos_bloqueantes": [v["nome"] for v in bloqueio],
    }

    if condicional:
        resultado["classificacao"] = None
        resultado["faixa"] = None
        resultado["confianca"] = None
    else:
        cls = classificar(score, central["blocos"], n_macro, n_exist, estado, cfg, fs)
        lo = classificar(max(0.0, score - w), central["blocos"], n_macro, n_exist, estado, cfg, fs)
        hi = classificar(min(100.0, score + w), central["blocos"], n_macro, n_exist, estado, cfg, fs)
        resultado["classificacao"] = cls
        faixas, confs = [], []
        # a escada pode devolver 1 ou 2 saídas consoante a classe-base (Crítico → 1): alinhar pelo índice
        lo = [lo[min(i, len(lo) - 1)] for i in range(len(cls))]
        hi = [hi[min(i, len(hi) - 1)] for i in range(len(cls))]
        for c, a, b in zip(cls, lo, hi):
            n = b["indice"] - a["indice"] + 1
            faixas.append((a["final"], b["final"]))
            confs.append("Alta" if n == 1 else "Média" if n == 2 else "Baixa")
        resultado["faixa"] = faixas
        resultado["confianca"] = confs

    if cfg["monte_carlo"]["ativo"] and score is not None:
        resultado["monte_carlo"] = monte_carlo(blocos, cfg, pais, mult, pen, n_macro, n_exist, estado, fs)

    if cfg.get("construto") == "duplo":
        co = agregar(blocos, cfg, pais, mult, "coesao")
        co_fs, _ = fit_share(blocos, cfg, "coesao")
        resultado["coesao"] = {"score": co["composto"], "blocos": co["blocos"], "fit_share": co_fs}
    if (cfg.get("longo_prazo") or {}).get("blocos"):
        lp = agregar(blocos, cfg, pais, mult, "longo_prazo")
        resultado["longo_prazo"] = {"score": lp["composto"], "blocos": lp["blocos"]}
    return resultado


def monte_carlo(blocos, cfg, pais, mult, pen, n_macro, n_exist, estado, fs=None) -> dict:
    mc = cfg["monte_carlo"]
    rng = random.Random(mc["semente"])
    sd = mc["desvio_padrao"]
    folhas = [f for bl in blocos if bl.grupo == "robustez" for l in bl.linhas for f in l.folhas if f.estado != "na"]
    estado_mc = "nao_funcional" if estado == "indeterminado" else estado
    contagem = {c: 0 for c in CLASSES}
    scores = []
    for _ in range(mc["simulacoes"]):
        s = {}
        for f in folhas:
            if f.estado == "excluido":
                # «uniforme» (método): o dado em falta pode ser qualquer valor; «ignorar»: fica em falta, como na
                # nota central — a margem mede só a incerteza dos valores estimados (usada no site)
                if mc.get("excluidos", "uniforme") == "uniforme":
                    s[f.id] = rng.uniform(0, 100)
            elif f.tipo in sd:
                s[f.id] = min(100.0, max(0.0, rng.gauss(f.score, sd[f.tipo])))
            elif f.estado == "ok":
                s[f.id] = f.score
        r = agregar(blocos, cfg, pais, mult, "robustez", scores=s)
        sc = max(0.0, r["composto"] - pen)
        scores.append(sc)
        c = classificar(sc, r["blocos"], n_macro, n_exist, estado_mc, cfg, fs)[0]
        contagem[c["final"]] += 1
    n = mc["simulacoes"]
    scores.sort()
    return {
        "probabilidades": {c: contagem[c] / n for c in reversed(CLASSES)},
        "p05": scores[int(0.05 * n)], "p50": scores[n // 2], "p95": scores[int(0.95 * n) - 1],
        "nota": "Estado indeterminado simulado como não funcional (pessimista)" if estado == "indeterminado" else "",
    }
