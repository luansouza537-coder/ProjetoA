"""Vetos (Passo 5, Secções 4.9 e 5)."""
from __future__ import annotations

from .escalas import limiar_vermelho

CLASSES = ["Crítico", "Frágil", "Intermédio", "Moderado", "Forte"]  # índice 0..4
FRAGIL, MODERADO = 1, 3

EVENTOS_DEFAULT = {"default", "atrasados", "reestruturacao", "em_distress"}
EVENTOS_CONFLITO = {"guerra", "controlo_territorial"}


def _linha(vid, cfg_v, valor=None, limiar=None, estado="nao", alerta=False, nota="", por_declarar=False):
    return {
        "id": vid,
        "nome": cfg_v["nome"],
        "categoria": cfg_v["categoria"],
        "valor": valor,
        "limiar": limiar,
        "estado": estado,  # acionado | nao | na | nao_verificavel
        "alerta": alerta,
        "nota": nota,
        "por_declarar": por_declarar,  # evento que o analista tem de declarar e não declarou
    }


def _perto(valor, limiar, tol) -> bool:
    try:
        return limiar != 0 and abs(float(valor) - float(limiar)) / abs(float(limiar)) <= tol
    except (TypeError, ValueError):
        return False


def _num(folha):
    """Valor numérico utilizável de uma folha, ou None."""
    if folha is None or folha.estado != "ok":
        return None
    return folha.valor


def avaliar_vetos(pais: dict, folhas: dict, cfg: dict, ctx: dict) -> list[dict]:
    tol = cfg["alerta_proximidade"]
    eventos = pais.get("eventos", {}) or {}
    na = set()
    for p in ctx["perfis"]:
        na |= set(cfg["perfis"][p].get("vetos_nao_aplicaveis", []))
    linhas = []

    for vid, cv in cfg["vetos"].items():
        if vid in na:
            linhas.append(_linha(vid, cv, estado="na", nota="Não aplicável pelo perfil"))
            continue

        if vid == "divida":
            f = folhas.get("divida_publica")
            v = _num(f)
            if v is None:
                linhas.append(_linha(vid, cv, estado="nao_verificavel", nota="Dívida pública sem dado válido"))
                continue
            grupo = "fx" if ctx["divida_fx"] else ctx["grupo_divida"]
            p75 = (pais.get("peer_group") or {}).get("divida_p75")
            limiar = float(p75) if p75 is not None and not ctx["divida_fx"] else limiar_vermelho(f.escala, grupo)
            fonte_lim = "P75 do peer group" if p75 is not None and not ctx["divida_fx"] else f"threshold fixo ({grupo})"
            if v <= limiar:
                linhas.append(_linha(vid, cv, v, limiar, "nao", _perto(v, limiar, tol), f"Limiar: {fonte_lim}"))
                continue
            if f.valor_5a is None:
                linhas.append(_linha(vid, cv, v, limiar, "nao_verificavel", True,
                                     f"Acima do limiar ({fonte_lim}); tendência a 5 anos não verificável"))
                continue
            var = v - float(f.valor_5a)
            ativo = var >= cv["crescente_pp"]
            linhas.append(_linha(vid, cv, v, limiar, "acionado" if ativo else "nao", not ativo,
                                 f"Limiar: {fonte_lim}; variação 5 anos {var:+.1f} p.p."))

        elif vid in ("reservas", "emp", "servico_divida"):
            fid = {"reservas": "reservas_meses", "emp": "emp", "servico_divida": "servico_divida"}[vid]
            v = _num(folhas.get(fid))
            lim = cv["limiar"]
            if v is None:
                linhas.append(_linha(vid, cv, limiar=lim, estado="nao_verificavel", nota="Sem dado válido"))
                continue
            ativo = v < lim if vid == "reservas" else v > lim
            linhas.append(_linha(vid, cv, v, lim, "acionado" if ativo else "nao", _perto(v, lim, tol)))

        elif vid == "inflacao":
            v = _num(folhas.get("inflacao_ipc"))
            defl = eventos.get("deflacao_persistente_com_recessao")
            lim = cv["limiar"]
            if v is None and defl is None:
                linhas.append(_linha(vid, cv, limiar=lim, estado="nao_verificavel", nota="Sem dado válido"))
                continue
            ativo = (v is not None and v > lim) or bool(defl)
            nota = "Deflação persistente com recessão" if defl else ""
            linhas.append(_linha(vid, cv, v, lim, "acionado" if ativo else "nao",
                                 v is not None and _perto(v, lim, tol), nota))

        elif vid == "hiperinflacao":
            v = _num(folhas.get("inflacao_ipc"))
            lim = cv["limiar"]
            if v is None:
                linhas.append(_linha(vid, cv, limiar=lim, estado="nao_verificavel", nota="Sem dado válido"))
                continue
            linhas.append(_linha(vid, cv, v, lim, "acionado" if v > lim else "nao", _perto(v, lim, tol)))

        elif vid == "conflito":
            ev = eventos.get("conflito")
            if ev is None:
                linhas.append(_linha(vid, cv, estado="nao_verificavel", nota="Evento não declarado", por_declarar=True))
            elif ev in EVENTOS_CONFLITO:
                linhas.append(_linha(vid, cv, ev, "guerra (≥1.000 mortes/ano) ou controlo territorial", "acionado"))
            else:
                alerta = ev == "baixa_intensidade"
                linhas.append(_linha(vid, cv, ev, "guerra (≥1.000 mortes/ano) ou controlo territorial", "nao", alerta,
                                     "Conflito de baixa intensidade (UCDP 25–999): alerta qualitativo" if alerta else ""))

        elif vid == "default":
            ev = eventos.get("default")
            dsa = folhas.get("dsa")
            dsa_v = str(dsa.valor).lower() if dsa is not None and dsa.estado == "ok" else None
            if ev is None and dsa_v is None:
                linhas.append(_linha(vid, cv, estado="nao_verificavel", nota="Evento não declarado e sem DSA", por_declarar=True))
                continue
            ativo = (ev in EVENTOS_DEFAULT) or dsa_v == "em_distress"
            alerta = not ativo and dsa_v == "alto"
            linhas.append(_linha(vid, cv, ev or f"DSA: {dsa_v}", "incumprimento, atrasados, reestruturação ou DSA «em distress»",
                                 "acionado" if ativo else "nao", alerta,
                                 "DSA com risco «alto»: alerta qualitativo" if alerta else ""))

        elif vid in ("crise_bancaria", "golpe"):
            chave = {"crise_bancaria": "crise_bancaria", "golpe": "golpe_24m"}[vid]
            ev = eventos.get(chave)
            if ev is None:
                linhas.append(_linha(vid, cv, estado="nao_verificavel", nota="Evento não declarado", por_declarar=True))
            else:
                linhas.append(_linha(vid, cv, bool(ev), "Sim", "acionado" if ev else "nao"))

        elif vid == "racionamento":
            if cfg["racionamento_divisas"]["modo"] != "veto":
                continue
            ev = pais.get("racionamento_divisas")
            if ev is None:
                linhas.append(_linha(vid, cv, estado="nao_verificavel", nota="Não declarado", por_declarar=True))
            else:
                linhas.append(_linha(vid, cv, bool(ev), "Sim", "acionado" if ev else "nao"))

        elif "indicador" in cv:          # veto genérico: indicador acima do limiar
            f = folhas.get(cv["indicador"])
            v = _num(f)
            v5 = getattr(f, "valor_5a", None) if v is not None else None
            if f is None:                # dado que não entra na nota (ex.: credit gap desde a v7.0): lê a entrada
                e = (pais.get("dados") or {}).get(cv["indicador"]) or {}
                janela = (cfg.get("janelas") or {}).get(cv.get("janela", "macro"), 3)
                if e.get("valor") is not None and e.get("ano") is not None and ctx["ano_ref"] - int(e["ano"]) <= janela:
                    v, v5 = float(e["valor"]), e.get("valor_5a")
            if cv.get("variacao_5a") and v is not None:     # v7.4: subida em 5 anos (p.p.) em vez do nível
                v = None if v5 is None else v - float(v5)
            lim = cv["limiar"]
            if v is None:
                linhas.append(_linha(vid, cv, limiar=lim, estado="nao_verificavel", nota="Sem dado válido"))
                continue
            linhas.append(_linha(vid, cv, v, lim, "acionado" if v > lim else "nao", _perto(v, lim, tol)))

        else:
            linhas.append(_linha(vid, cv, estado="nao_verificavel", nota="Veto sem regra de avaliação no motor"))
    return linhas


def estado_funcional(pais: dict) -> str:
    teste = pais.get("teste_funcionalidade") or {}
    valores = list(teste.values())
    if valores.count("cumprido") >= 3:
        return "funcional"
    if valores.count("falhado") >= 3:
        return "nao_funcional"
    return "indeterminado"


def aplicar_escada(base: int, n_macro: int, n_exist: int, estado: str) -> list[tuple[int, str]]:
    """Escada única de vetos (4.9). Devolve uma ou duas (classe, etiqueta)."""
    if base == 0:
        return [(0, "")]
    total = n_macro + n_exist
    if total == 0:
        return [(base, "")]
    if total >= 2:
        return [(0, "2+ vetos")]
    if n_macro == 1:
        return [(max(base - 1, FRAGIL), "1 veto macro")]
    funcional = (min(max(base - 1, FRAGIL), MODERADO), "alerta geopolítico (Estado funcional)")
    nao_funcional = (max(base - 2, FRAGIL), "Estado não funcional")
    if estado == "funcional":
        return [funcional]
    if estado == "nao_funcional":
        return [nao_funcional]
    return [funcional, nao_funcional]
