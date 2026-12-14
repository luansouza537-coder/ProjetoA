"""Pipeline de dados automático: APIs públicas -> arquivos de entrada do motor -> resultados."""


CORTES_CLASSE = (25, 40, 55, 75)


def arredondar_nota(score: float | None) -> float | None:
    """Nota com 1 casa decimal, sem nunca chegar por arredondamento a um limite de classe que a nota exata não
    atinge (74,96 fica 74,9 e não 75,0, que leria como Forte)."""
    if score is None:
        return None
    r = round(score, 1)
    if any(score < c <= r for c in CORTES_CLASSE):
        return int(score * 10) / 10
    return r
