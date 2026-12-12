"""Testes do pipeline (sem rede): séries derivadas, escolha do ano e montagem da entrada."""
import pathlib

import pytest
import yaml

from motor import analisar, carregar_config
from pipeline.baixar import chave, series_necessarias
from pipeline.montar import DERIVADOS, montar_pais, percentis_wgi, series_do_indicador

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTES = yaml.safe_load((RAIZ / "pipeline" / "fontes.yaml").read_text(encoding="utf-8"))
CFG = carregar_config(RAIZ / "config" / "v6.7.yaml")


def test_todos_os_indicadores_existem_no_metodo():
    ids = set()
    v7 = carregar_config(RAIZ / "config" / "v7-rascunho.yaml")
    v69 = carregar_config(RAIZ / "config" / "v6.9.yaml")
    v71 = carregar_config(RAIZ / "config" / "v7.1.yaml")
    for b in [*CFG["blocos"].values(), *v7["blocos"].values(), *v69["blocos"].values(), *v71["blocos"].values()]:
        for lid, linha in b["indicadores"].items():
            ids |= set(linha["sub"]) if "sub" in linha else {lid}
    entradas_derivadas = {"ied_liquido", "regime"}  # entrada do Basic Balance; tipo de regime (só informativo)
    assert set(FONTES["indicadores"]) - ids <= entradas_derivadas


def test_reer_desvio_contra_media_de_10_anos():
    reer = {a: 100.0 for a in range(2010, 2020)} | {2020: 120.0}
    assert DERIVADOS["reer_desvio"]({"reer": reer})[2020] == pytest.approx(20)


def test_juros_receita():
    s = {"primario": {2024: 1.0}, "global": {2024: -3.0}, "receita": {2024: 25.0}}
    assert DERIVADOS["juros_receita"](s)[2024] == pytest.approx(16)


def test_ied_liquido_sinal_bpm6():
    # BoP líquido negativo = entrada líquida de IED -> positivo no Basic Balance
    assert DERIVADOS["ied_liquido"]({"ied": {2024: -2e9}, "pib": {2024: 100e9}})[2024] == pytest.approx(2)


def test_percentil_wgi():
    est = {"AAA": {2023: 1.5}, "BBB": {2023: 0.0}, "CCC": {2023: -1.0}, "AGG": {2023: 9.9}}
    p = percentis_wgi(est, {"AAA", "BBB", "CCC"})
    assert p["AAA"][2023] == 100 and p["BBB"][2023] == 50 and p["CCC"][2023] == 0


def test_escala_gini():
    spec = FONTES["indicadores"]["gini"]
    brutos = {chave(spec): {"XXX": {2022: 44.0}}}
    assert series_do_indicador(spec, brutos, {"XXX"})["XXX"][2022] == pytest.approx(0.44)


def _brutos_sinteticos():
    brutos = {}
    for s in series_necessarias(FONTES):
        brutos[chave(s)] = {"XXX": {a: 10.0 for a in range(2010, 2027)}}
    return brutos


def test_montagem_escolhe_ano_e_tipo():
    brutos = _brutos_sinteticos()
    finais = {ind: series_do_indicador(spec, brutos, {"XXX"}) for ind, spec in FONTES["indicadores"].items()}
    meta = {"iso3": "XXX", "nome": "Teste", "regiao": "R", "rendimento": "UMC", "emprestimo": "IBD"}
    e = montar_pais(meta, 2025, finais, FONTES, {})
    assert e["dados"]["fbkf"]["ano"] == 2025 and e["dados"]["fbkf"]["valor_5a"] == 10.0
    assert e["dados"]["divida_publica"]["tipo"] == "observado"
    e26 = montar_pais(meta, 2026, finais, FONTES, {})
    assert e26["dados"]["divida_publica"]["tipo"] == "projecao"       # FMI a partir de 2026
    assert e26["dados"]["fbkf"]["tipo"] == "observado"
    assert e["acesso_mercado"] is True and e["grupo_rendimento"] == "medio_alto" and e["perfis"] == ["P4"]
    r = analisar(e, CFG)                                                 # a entrada é aceite pelo motor
    assert r["score"] is not None
    assert "eventos de veto por declarar" in r["motivo_condicional"]


def test_eventos_declarados_desbloqueiam():
    brutos = _brutos_sinteticos()
    finais = {ind: series_do_indicador(spec, brutos, {"XXX"}) for ind, spec in FONTES["indicadores"].items()}
    meta = {"iso3": "XXX", "nome": "Teste", "regiao": "R", "rendimento": "LIC", "emprestimo": "IDX"}
    ev = {"XXX": {2025: {"conflito": "nenhum", "default": "nenhum"}}}
    e = montar_pais(meta, 2025, finais, FONTES, ev)
    assert e["acesso_mercado"] is False
    r = analisar(e, CFG)
    assert "eventos de veto" not in r["motivo_condicional"]


def test_hp_de_uma_reta_e_a_propria_reta():
    from pipeline.montar import tendencia_hp
    y = [2.0 * i + 1 for i in range(15)]
    assert tendencia_hp(y, 1562.5) == pytest.approx(y)


def test_credit_gap_unilateral_e_com_minimo_de_anos():
    c = {a: 50.0 for a in range(1990, 2005)} | {2005: 70.0}
    gap = DERIVADOS["credit_gap"]({"credito": c})
    assert 1998 not in gap and 1999 in gap               # 10 anos seguidos
    assert gap[2004] == pytest.approx(0, abs=1e-9)
    assert gap[2005] > 15                                # boom de crédito → gap positivo
    c2 = c | {2006: 50.0}
    assert DERIVADOS["credit_gap"]({"credito": c2})[2005] == pytest.approx(gap[2005])   # não usa o futuro


def test_emendar_credito_com_serie_historica():
    from pipeline.montar import emendar_credito
    atual = {2001: 100.0, 2002: 110.0}
    hist = {1997: 40.0, 1998: 45.0, 2001: 50.0}
    c = emendar_credito(atual, hist)
    assert c[1997] == pytest.approx(80) and c[1998] == pytest.approx(90)
    assert c[1999] == pytest.approx(93.33, abs=0.01)           # buraco de 2 anos interpolado


def test_imputacao_prudente_usa_pior_quartil_dos_parecidos():
    from pipeline.montar import imputar
    cfg = carregar_config(RAIZ / "config" / "v6.9.yaml")
    metas, entradas = [], []
    for i, v in enumerate([10, 20, 30, 40, 50]):          # democracia: quanto mais alto, melhor
        metas.append({"iso3": f"P{i}", "regiao": "R", "nome": f"P{i}"})
        entradas.append({"ano_referencia": 2025, "grupo_rendimento": "alto",
                         "dados": {"democracia": {"valor": v, "tipo": "observado", "ano": 2024}}})
    metas.append({"iso3": "SEM", "regiao": "R", "nome": "Sem dados"})
    entradas.append({"ano_referencia": 2025, "grupo_rendimento": "alto",
                     "dados": {"democracia": {"valor": 90, "tipo": "observado", "ano": 2015}}})   # fora da janela
    imputar(metas, entradas, cfg)
    e = entradas[-1]["dados"]["democracia"]
    assert e["valor"] == 20 and e["tipo"] == "triangulado" and e["imputado"]
    assert entradas[0]["dados"]["democracia"]["valor"] == 10          # dados reais ficam como estão
    assert "2015" in e["nota"]


def test_owid_mapa_de_regime(monkeypatch):
    import io
    from pipeline import baixar
    texto = ("entity,code,year,regime_row_owid\nOman,OMN,2025,Closed autocracy\nKosovo,OWID_KOS,2025,Electoral democracy\n"
             "World,OWID_WRL,2025,Liberal democracy\n")

    class R(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *a): pass
    monkeypatch.setattr(baixar.urllib.request, "urlopen", lambda pedido, timeout=0: R(texto.encode()))
    d = baixar._baixar_owid(FONTES["indicadores"]["regime"], (2000, 2026))
    assert d == {"OMN": {2025: 0.0}, "XKX": {2025: 2.0}}


def test_emp_em_desvios_padrao_e_sem_futuro():
    anos = range(1995, 2016)
    cambio = {a: 100.0 * (1.02 ** (a - 1995)) * (1 + 0.01 * ((-1) ** a)) for a in anos}   # depreciação suave
    reservas = {a: 50.0 * (1.03 ** (a - 1995)) * (1 + 0.02 * ((-1) ** a)) for a in anos}
    cambio[2016], reservas[2016] = cambio[2015] * 1.5, reservas[2015] * 0.7          # crise: moeda cai, reservas caem
    e = DERIVADOS["emp"]({"cambio": cambio, "reservas": reservas})
    assert e[2016] > 2 and abs(e[2015]) < 2
    assert DERIVADOS["emp"]({"cambio": {**cambio, 2017: cambio[2016]}, "reservas": {**reservas, 2017: reservas[2016]}})[2016] \
        == pytest.approx(e[2016])      # acrescentar um ano futuro não muda o valor de 2016


def test_ignorar_dados_mantem_versoes_antigas_reprodutiveis():
    from pipeline.montar import montar_ano
    v68 = carregar_config(RAIZ / "config" / "v6.8.yaml")
    v70 = carregar_config(RAIZ / "config" / "v7.0.yaml")
    meta = {"iso3": "XYZ", "nome": "X", "regiao": "R", "rendimento": "HIC", "emprestimo": "LNX"}
    finais = {k: {} for k in FONTES["indicadores"]}
    finais["democracia"] = {"XYZ": {2024: 80.0}}
    finais["emp"] = {"XYZ": {2024: 1.0}}
    assert "democracia" not in montar_ano([meta], 2025, finais, FONTES, {}, v68)[0]["dados"]
    assert {"democracia", "emp"} <= set(montar_ano([meta], 2025, finais, FONTES, {}, v70)[0]["dados"])


def test_pib_recente_para_avaliar_default():
    from pipeline.eventos import avaliar_default, pib_recente
    pib = {2018: 100e9, 2019: 105e9, 2020: 107e9}          # o Banco Mundial deixou de publicar depois de 2020
    assert pib_recente(pib, 2024) == 107e9 and pib_recente(pib, 2026) is None
    estado, nota = avaliar_default({"FC bank loans": 3000.0}, pib_recente(pib, 2024))
    assert estado == "default" and "privados" in nota


def test_dependencia_de_cereais_fao():
    s = {"producao": {2024: 60.0}, "importacoes": {2024: 50.0}, "exportacoes": {2024: 10.0}}
    assert DERIVADOS["dep_cereais"](s)[2024] == pytest.approx(50)       # 50 / (60 + 50 − 10)
    s = {"producao": {2024: 1.0}, "importacoes": {2024: 50.0}, "exportacoes": {2024: 45.0}}
    assert DERIVADOS["dep_cereais"](s)[2024] == 100                     # reexportação: limitado a 100%


def test_owid_chave_distingue_colunas_e_media_de_colunas(monkeypatch):
    import io
    from pipeline import baixar
    a = {"fonte": "owid", "codigo": "x", "coluna": "imp"}
    b = {"fonte": "owid", "codigo": "x", "coluna": "exp"}
    assert chave(a) != chave(b)
    texto = "entity,code,year,cap_a,cap_b,cap_c\nDenmark,DNK,2024,100,80,\nChad,TCD,2024,40,,\n"

    class R(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *x): pass
    monkeypatch.setattr(baixar.urllib.request, "urlopen", lambda pedido, timeout=0: R(texto.encode()))
    d = baixar._baixar_owid({"fonte": "owid", "codigo": "x", "colunas": ["cap_"], "minimo_colunas": 2}, (2000, 2026))
    assert d == {"DNK": {2024: 90.0}}                                   # Chade só tem 1 coluna: fica de fora
