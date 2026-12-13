"""Risco de crise bancária: um indicador à parte, fora da nota.

Porquê à parte: no backtest a nota antecipa defaults e crises cambiais (AUC 0,75), mas não as bancárias.
As crises bancárias acontecem sobretudo em países ricos com crédito a crescer depressa (2007–2008), que têm notas
altas. Este índice usa só os sinais que antecipam crises bancárias:

    sinal                                         0 (seguro) … 100 (risco)   AUC sozinho (1998–2014)
    crédito acima da tendência (credit gap)       0 → 10 p.p. do PIB          0,77
    subida do crédito em 5 anos                   5 → 20 p.p. do PIB          0,78
    nível do crédito privado                      60 → 120% do PIB            0,79
    dívida das famílias                           40 → 80% do PIB             0,73
    capital dos bancos (baixo = risco)            12 → 6% dos ativos          0,68

Índice = média dos sinais com dados recentes (pelo menos 2). Calibração: crise bancária nos 3 anos seguintes,
1998–2014. AUC do índice 0,79; só entre países de rendimento alto 0,75, contra 0,55 do PIB per capita, por isso
não mede só a riqueza. Os limites dos sinais são números redondos escolhidos antes do teste, não ajustados a ele.
"""
from __future__ import annotations

IDADE_MAX = 3            # dados com mais anos do que isto face ao ano de referência não contam
MINIMO_SINAIS = 2
NIVEIS = [(50, "alto"), (25, "medio"), (0, "baixo")]
NIVEL_TXT = {"alto": "Alto", "medio": "Médio", "baixo": "Baixo"}

# id, nome, função(dados) -> valor, valor seguro, valor de risco, formato do valor
SINAIS = [
    ("credit_gap", "Crédito acima da tendência", lambda d: d["credit_gap"]["valor"], 0, 10, "{v} p.p. do PIB"),
    ("subida_credito", "Subida do crédito em 5 anos",
     lambda d: d["credito_privado"]["valor"] - d["credito_privado"]["valor_5a"], 5, 20, "{v} p.p. do PIB"),
    ("credito_privado", "Crédito a famílias e empresas", lambda d: d["credito_privado"]["valor"], 60, 120, "{v}% do PIB"),
    ("divida_familias", "Dívida das famílias", lambda d: d["divida_familias"]["valor"], 40, 80, "{v}% do PIB"),
    ("capital_bancario", "Capital dos bancos", lambda d: d["capital_bancario"]["valor"], 12, 6, "{v}% dos ativos"),
]
_BASE = {"credit_gap": "credit_gap", "subida_credito": "credito_privado", "credito_privado": "credito_privado",
         "divida_familias": "divida_familias", "capital_bancario": "capital_bancario"}


def _risco(x: float, seguro: float, risco: float) -> float:
    return max(0.0, min(100.0, (x - seguro) / (risco - seguro) * 100))


def calcular(dados: dict, ano_ref: int) -> dict | None:
    """{"indice": 0–100, "nivel": alto|medio|baixo, "sinais": [...]}, ou None sem sinais suficientes."""
    sinais = []
    for sid, nome, f, seguro, risco, fmt in SINAIS:
        base = dados.get(_BASE[sid])
        if not isinstance(base, dict) or base.get("ano") is None or base.get("tipo") in ("triangulado", "excluido"):
            continue
        if ano_ref - int(base["ano"]) > IDADE_MAX:
            continue
        try:
            v = float(f(dados))
        except (KeyError, TypeError, ValueError):
            continue
        sinais.append({"id": sid, "nome": nome, "valor": round(v, 1), "ano": int(base["ano"]),
                       "risco": round(_risco(v, seguro, risco), 1), "formato": fmt})
    if len(sinais) < MINIMO_SINAIS:
        return None
    indice = sum(s["risco"] for s in sinais) / len(sinais)
    nivel = next(n for lim, n in NIVEIS if indice >= lim)
    return {"indice": round(indice, 1), "nivel": nivel, "sinais": sinais}
