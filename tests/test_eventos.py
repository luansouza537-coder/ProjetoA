"""Testes das regras da base de eventos (sem rede)."""
import pathlib

from pipeline.eventos import avaliar_default, crises_bancarias, crises_cambiais, nova_crise_default

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PIB = 10_000e6          # 10 bilhões USD; valores dos credores em milhões USD


def test_atrasados_ao_fmi_sao_default():
    assert avaliar_default({"IMF": 5}, PIB)[0] == "default"             # 0,05% do PIB
    assert avaliar_default({"IMF": 5}, None)[0] == "default"            # sem PIB: prudência
    estado, nota = avaliar_default({"IMF": 1}, PIB)                     # 0,01%: atraso de calendário (Brasil 2006)
    assert estado is None and nota.startswith("A REVER: atrasos ao FMI")


def test_credores_privados_externos_acima_do_limiar():
    assert avaliar_default({"FC bonds": 60}, PIB)[0] == "default"        # 0,6% do PIB
    assert avaliar_default({"FC bonds": 40}, PIB)[0] is None             # 0,4% do PIB


def test_incumprimento_oficial_vai_para_revisao_sem_veto():
    estado, nota = avaliar_default({"Paris Club": 200}, PIB)
    assert estado is None and nota.startswith("A REVER")


def test_atrasos_internos_nao_contam():
    assert avaliar_default({"Domestic arrears": 5000}, PIB) == (None, "")


def test_novo_episodio_entrada_e_agravamento():
    assert nova_crise_default({"FC bonds": 100}, {}, PIB, PIB)
    legado = {"Other private creditors": 200}                            # 2% do PIB, contínuo
    assert not nova_crise_default(legado, legado, PIB, PIB)
    assert nova_crise_default(legado | {"FC bonds": 50}, legado, PIB, PIB)
    assert nova_crise_default({"Other private creditors": 450}, legado, PIB, PIB)


def test_crise_cambial_exige_salto():
    s = {2000: 1.0, 2001: 1.5, 2002: 2.1, 2003: 2.2}                    # +50%, +40%, +5%
    assert crises_cambiais({"XXX": s}) == {"XXX": {2001}}


def test_crises_bancarias_laeven_valencia():
    lv = crises_bancarias(RAIZ / "dados" / "fontes_eventos" / "crises_bancarias_laeven_valencia_2018.csv")
    assert 2008 in lv["USA"] or 2007 in lv["USA"]
    assert lv["UKR"] == {2008, 2014}


def test_adesao_ao_euro_nao_e_crise_cambial():
    s = {2006: 0.47, 2007: 0.44, 2008: 0.68, 2009: 0.72}        # libra cipriota → euro
    assert crises_cambiais({"CYP": s}) == {}


def test_auc():
    from pipeline.backtest import auc
    assert auc([1, 2], [3, 4]) == 1.0           # crises sempre com score mais baixo
    assert auc([3, 4], [1, 2]) == 0.0
    assert auc([1, 3], [1, 3]) == 0.5


def test_teste_funcionalidade_passa_para_os_anos_seguintes():
    from pipeline.eventos import juntar_eventos
    teste = {"criterios": {"c1": "cumprido"}}
    auto = {"ISR": {2025: {}, 2026: {}}, "BRA": {2026: {}}}
    juntos = juntar_eventos(auto, {"ISR": {2025: {"teste_funcionalidade": teste}}})
    assert juntos["ISR"][2026]["teste_funcionalidade"] == teste
    assert "teste_funcionalidade" not in juntos["BRA"][2026]
