"""Validação automática dos dados antes de publicar (revisão de dados de 2026).

    python -m pipeline validar --ano 2025

Procura, nos valores que cada país usa na avaliação do ano:
- valores fora dos limites plausíveis (pipeline/validacao.yaml, `limites`);
- quebras de série (valor muito diferente da mediana dos 5 anos anteriores);
- contradições entre fontes que medem o mesmo (diferença em percentis);
- eventos por confirmar (defaults herdados da última edição BoC–BoE) — só aviso, não faz falhar.
- atrasos por decidir (atrasos a credores oficiais marcados “A REVER”) — só aviso, não faz falhar.

Anomalias já revisadas ficam em dados/validacao_revista.yaml (valor real, com explicação) ou foram tratadas em
dados/correcoes.yaml. Qualquer anomalia nova faz o comando sair com código 1 (a atualização automática para).
"""
from __future__ import annotations

import math
import pathlib
import statistics

import yaml


def _ler(f: pathlib.Path) -> dict:
    return (yaml.safe_load(f.read_text(encoding="utf-8")) or {}) if f.exists() else {}


def _percentis(valores: dict) -> dict:
    """Percentil de cada país (0 a 100). Valores empatados recebem o posto médio: antes, o desempate dependia da ordem
    de um set (aleatória em cada execução) e o mesmo país podia sair com percentil 95 ou 97."""
    ordem = sorted(valores, key=lambda k: (valores[k], k))
    n = len(ordem)
    if n <= 1:
        return {k: 50.0 for k in ordem}
    out, i = {}, 0
    while i < n:
        j = i
        while j + 1 < n and valores[ordem[j + 1]] == valores[ordem[i]]:
            j += 1
        for k in ordem[i:j + 1]:
            out[k] = (i + j) / 2 / (n - 1) * 100
        i = j + 1
    return out


IDADE_MAX = 5      # valores mais antigos do que isto já não entram na avaliação: não se verificam


def _usado(serie: dict, ano: int):
    anos = [a for a, v in serie.items() if ano - IDADE_MAX <= a <= ano and v is not None and math.isfinite(v)]
    return (max(anos), serie[max(anos)]) if anos else (None, None)


def anomalias(finais: dict, isos: set[str], ano: int, regras: dict) -> list[dict]:
    out = []
    for ind, (lo, hi) in (regras.get("limites") or {}).items():
        for iso in sorted(isos):
            t, v = _usado(finais.get(ind, {}).get(iso, {}), ano)
            if v is not None and not (lo <= v <= hi):
                out.append({"pais": iso, "indicador": ind, "ano": t, "verificacao": "limite",
                            "detalhe": f"{v:.4g} fora de [{lo}, {hi}]"})
    q = regras.get("quebras") or {}
    for ind in q.get("indicadores") or []:
        for iso in sorted(isos):
            s = finais.get(ind, {}).get(iso, {})
            t, v = _usado(s, ano)
            if v is None:
                continue
            ant = [s[a] for a in range(t - 6, t) if a in s]
            if len(ant) < 3:
                continue
            m = statistics.median(ant)
            if m > 0 and v > 0 and (v / m > q["racio"] or v / m < 1 / q["racio"]) and abs(v - m) > q["minimo"]:
                out.append({"pais": iso, "indicador": ind, "ano": t, "verificacao": "quebra",
                            "detalhe": f"mediana dos anos anteriores {m:.4g} → {v:.4g}"})
    for c in regras.get("cruzamentos") or []:
        va, vb = {}, {}
        for iso in isos:
            ta, a = _usado(finais.get(c["a"], {}).get(iso, {}), ano)
            tb, b = _usado(finais.get(c["b"], {}).get(iso, {}), ano)
            if a is not None and b is not None and ano - ta <= 3 and ano - tb <= 3:
                va[iso], vb[iso] = a, b
        pa, pb = _percentis(va), _percentis(vb)
        for iso in sorted(pa):
            if abs(pa[iso] - pb[iso]) > c["max_percentis"]:
                out.append({"pais": iso, "indicador": f"{c['a']}~{c['b']}", "ano": ano, "verificacao": "cruzamento",
                            "detalhe": f"{c['nome']}: percentil {pa[iso]:.0f} vs {pb[iso]:.0f}"})
    return out


def eventos_por_confirmar(eventos: dict, ano: int) -> list[dict]:
    """Defaults e conflitos herdados da última edição da fonte (o ano ainda não está coberto) e não declarados."""
    out = []
    for iso, anos in sorted((k, v) for k, v in eventos.items() if not str(k).startswith("_")):
        ev = (anos or {}).get(ano) or {}
        for chave, nota in (("default", "nota_default"), ("conflito", "nota_conflito")):
            # inclui as declarações manuais de um ano anterior que se mantêm (“declaração de …”): confirmar todos os anos
            if ev.get(chave) not in (None, "nenhum") and ("última edição" in str(ev.get(nota, ""))
                                                          or "declaração de" in str(ev.get(nota, ""))):
                out.append({"pais": iso, "indicador": chave, "ano": ano, "verificacao": "evento", "detalhe": ev[nota],
                            "valor": ev[chave]})
    return out


def atrasos_por_decidir(eventos: dict, ano: int) -> list[dict]:
    """Atrasos a credores oficiais ou em moeda local que a regra automática não trata como calote (ficam
    marcados “A REVER” e não disparam alerta). Precisam de uma decisão em `dados/eventos.yaml`."""
    out = []
    for iso, anos in sorted((k, v) for k, v in eventos.items() if not str(k).startswith("_")):
        ev = (anos or {}).get(ano) or {}
        nota = str(ev.get("nota_default", ""))
        if "A REVER" in nota and ev.get("default") in (None, "nenhum"):
            out.append({"pais": iso, "indicador": "default", "ano": ano, "verificacao": "por decidir",
                        "detalhe": nota.split(";")[0].replace("A REVER: ", ""), "valor": None})
    return out


def fontes_desatualizadas(eventos: dict, ano: int) -> list[str]:
    """Avisos quando a última edição de uma base de eventos tem mais de um ano de atraso face ao ano avaliado."""
    cob = eventos.get("_cobertura") or {}
    avisos = []
    for chave, nome, onde in (("defaults_ate", "Defaults soberanos (BoC–BoE)", "URL_BOC e o nome da folha em pipeline/eventos.py"),
                              ("conflitos_ate", "Conflitos armados (UCDP/PRIO)", "URL_UCDP em pipeline/eventos.py")):
        if cob.get(chave) is not None and ano - int(cob[chave]) > 1:
            avisos.append(f"{nome}: última edição cobre {cob[chave]}, o ano avaliado é {ano}. "
                          f"Procurar a edição nova e atualizar {onde}.")
    return avisos


def _chave(a: dict) -> tuple:
    return (a["pais"], a["indicador"], None if a.get("ano") is None else int(a["ano"]), a["verificacao"])


def validar(raiz: pathlib.Path, finais: dict, isos: set[str], ano: int, eventos: dict, nomes: dict) -> tuple[str, int]:
    """(relatório em Markdown, número de anomalias a revisar)."""
    regras = _ler(raiz / "pipeline" / "validacao.yaml")
    revistas = {_chave(r): r for r in (_ler(raiz / "dados" / "validacao_revista.yaml").get("revistas") or [])}
    todas = anomalias(finais, isos, ano, regras)

    def revista(a):         # uma revisão sem `ano` vale para todos os anos (valor real e persistente)
        return revistas.get(_chave(a)) or revistas.get((a["pais"], a["indicador"], None, a["verificacao"]))

    for a in todas:
        if revista(a):
            revistas.setdefault(_chave(a), revista(a))
    novas = [a for a in todas if not revista(a)]
    vistas = [a for a in todas if revista(a)]
    obsoletas = sorted(k for k in set(revistas) - {_chave(a) for a in todas} if k[2] is not None)
    confirmar = eventos_por_confirmar(eventos, ano)
    desatualizadas = fontes_desatualizadas(eventos, ano)

    def tabela(lista, com_nota=False):
        if not lista:
            return ["Nenhuma.", ""]
        linhas = ["| País | Indicador | Ano | Verificação | Detalhe |" + (" Revisão |" if com_nota else ""),
                  "|---|---|---|---|---|" + ("---|" if com_nota else "")]
        for a in lista:
            nota = f" {revistas[_chave(a)].get('nota', '')} |" if com_nota else ""
            linhas.append(f"| {nomes.get(a['pais'], a['pais'])} ({a['pais']}) | {a['indicador']} | {a['ano']} | "
                          f"{a['verificacao']} | {a['detalhe']} |{nota}")
        return linhas + [""]

    md = [f"# Validação dos dados — ano de referência {ano}", "",
          "Gerado por `python -m pipeline validar`. Regras em `pipeline/validacao.yaml`; correções em "
          "`dados/correcoes.yaml`; anomalias revisadas em `dados/validacao_revista.yaml`.", "",
          f"**A revisar: {len(novas)}** · já revisadas: {len(vistas)} · eventos por confirmar: {len(confirmar)} · "
          f"fontes desatualizadas: {len(desatualizadas)}", "",
          "## Anomalias a revisar", ""] + tabela(novas)
    if desatualizadas:
        md += ["## Fontes desatualizadas", ""] + [f"- {a}" for a in desatualizadas] + [""]
    md += ["## Eventos por confirmar", "",
           "Defaults e conflitos herdados da última edição da fonte. Confirmar e declarar em `dados/eventos.yaml`.", ""]
    md += tabela(confirmar)
    decidir = atrasos_por_decidir(eventos, ano)
    md += ["## Atrasos por decidir", "",
           "Atrasos a credores oficiais ou em moeda local registrados pelo Bank of Canada / Bank of England. A regra "
           "automática não os trata como calote, por isso não há alerta grave. Decidir caso a caso em "
           "`dados/eventos.yaml` (`default: atrasados` ou `default: nenhum` com a justificação).", ""]
    md += tabela(decidir)
    md += ["## Anomalias já revisadas", ""] + tabela(vistas, com_nota=True)
    if obsoletas:
        md += ["## Revisões que já não se aplicam", "",
               "Podem sair de `dados/validacao_revista.yaml`: " + ", ".join(f"{p} {i} {a} ({v})" for p, i, a, v in obsoletas), ""]
    return "\n".join(md), len(novas)
