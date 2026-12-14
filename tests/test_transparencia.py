"""Testes da camada de transparência: nota contra PIB per capita, tipo de mudança e idade dos dados."""
import csv
import types

from pipeline.backtest import comparar_com_renda
from pipeline.paginas_extra import tipo_mudanca
from pipeline.site import idade_dados


def _painel(tmp_path, linhas):
    f = tmp_path / "painel.csv"
    with open(f, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["iso3", "ano", "score", "default", "cambial", "qualquer"])
        w.writeheader()
        w.writerows(linhas)
    return f


def test_comparar_com_renda_usa_os_mesmos_pais_anos(tmp_path):
    # A nota separa as crises na perfeição; o PIB per capita, ao contrário, é mais alto nos países com crise.
    linhas, pib = [], {}
    for i in range(20):
        iso, crise = f"P{i:02d}", i < 5
        linhas.append({"iso3": iso, "ano": 2010, "score": 30 if crise else 80, "default": int(crise),
                       "cambial": int(crise), "qualquer": int(crise)})
        pib[iso] = {"2010": 50000 if crise else 5000}
    linhas.append({"iso3": "SEM", "ano": 2010, "score": 10, "default": 1, "cambial": 1, "qualquer": 1})  # sem PIB: fora
    r = comparar_com_renda(_painel(tmp_path, linhas), pib, reps=50)
    assert r["qualquer"]["obs"] == 20 and r["qualquer"]["crises"] == 5
    assert r["qualquer"]["auc_nota"] == 1.0 and r["qualquer"]["auc_pib"] == 0.0
    lo, hi = r["qualquer"]["ic_diferenca"]
    assert lo > 0 and hi <= 1.0


def test_tipo_de_mudanca():
    evento = {"razoes": ["novo alerta grave: guerra", "Economia e produção −44"]}
    assert tipo_mudanca(evento, "ano") == "Evento (guerra ou calote)"
    # “dívida pública alta e subindo” é um alerta macro, não um evento
    macro = {"razoes": ["deixou de ter o alerta grave: dívida pública alta e subindo"]}
    assert tipo_mudanca(macro, "ano") == "Mudança nos dados do país"
    assert tipo_mudanca(macro, "atualizacao") == "Revisão de dados ou do método"
    assert tipo_mudanca({"razoes": ["deixou de ter dados suficientes para uma nota"]}, "ano") == "Dados disponíveis"


def test_idade_dos_dados_e_a_mediana_dos_indicadores_usados():
    F = lambda ano, estado="ok", score=50: types.SimpleNamespace(ano=ano, estado=estado, score=score)
    folhas = [F(2025), F(2024), F(2023), F(2021), F(2019, "excluido"), F(2018, score=None)]
    r = {"blocos": [types.SimpleNamespace(linhas=[types.SimpleNamespace(folhas=folhas)])]}
    assert idade_dados(r) == (2023, 4)


def test_ultimo_dado_proprio_aparece_com_o_valor():
    from pipeline.montar import _ultimo_proprio
    assert _ultimo_proprio({"valor": 75.4, "ano": 2019}) == \
        " (último dado do próprio país: 75,4 em 2019, antigo demais para a nota)"
    assert _ultimo_proprio({"ano": 2019}) == " (último dado próprio: 2019)"
    assert _ultimo_proprio(None) == ""


def test_notas_congeladas_da_v81_nao_mudam():
    """Base da etapa prospectiva do teste com anos novos (docs/teste_futuro.md): não pode ser editada."""
    import hashlib
    import pathlib
    f = pathlib.Path(__file__).resolve().parent.parent / "resultados" / "congelado" / "v8.1-2025" / "resumo.csv"
    assert hashlib.sha256(f.read_bytes()).hexdigest().startswith("4f82ceb37d803000")


def test_percentis_com_empates_sao_deterministicos():
    from pipeline.validar import _percentis
    p = _percentis({"C": 100, "A": 100, "B": 50, "D": 0})
    import pytest
    assert p["A"] == p["C"] == pytest.approx(250 / 3) and p["B"] == pytest.approx(100 / 3) and p["D"] == 0
