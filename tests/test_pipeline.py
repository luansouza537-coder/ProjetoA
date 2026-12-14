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
    v77 = carregar_config(RAIZ / "config" / "v7.7.yaml")
    v79 = carregar_config(RAIZ / "config" / "v7.9.yaml")
    v81 = carregar_config(RAIZ / "config" / "v8.1.yaml")
    for b in [*CFG["blocos"].values(), *v7["blocos"].values(), *v69["blocos"].values(), *v71["blocos"].values(),
              *v77["blocos"].values(), *v79["blocos"].values(), *v81["blocos"].values()]:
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
    e["dados"].pop("pefa", None)                                     # ignorado pela v6.7 (montar_ano)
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
    e["dados"].pop("pefa", None)                                     # ignorado pela v6.7 (montar_ano)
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


# ---------------------------------------------------------------- revisão de dados de 2026

def test_dep_cereais_de_grande_exportador_nao_explode():
    s = {"producao": {2024: 55.65}, "importacoes": {2024: 0.36}, "exportacoes": {2024: 54.41}}   # Ucrânia 2024 (Mt)
    assert DERIVADOS["dep_cereais"](s)[2024] < 1


def test_correcoes_anular_valor_e_aviso():
    from pipeline.montar import CHAVE_CORRECOES, aplicar_correcoes
    finais = {"neet": {"BLR": {2022: 5.2, 2024: 65.7}}, "gini": {"IND": {2023: 0.23}}, "movel": {"FJI": {2024: 574.0}}}
    aplicar_correcoes(finais, [
        {"pais": "BLR", "indicador": "neet", "ano": 2024, "acao": "anular", "motivo": "erro"},
        {"pais": ["IND"], "indicador": "gini", "anos": [2015, 2025], "acao": "aviso", "motivo": "consumo"},
        {"pais": "FJI", "indicador": "movel", "ano": 2024, "acao": "valor", "valor": 110, "motivo": "erro", "fonte": "UIT"},
    ])
    assert finais["neet"]["BLR"] == {2022: 5.2}
    assert finais["gini"]["IND"] == {2023: 0.23} and finais["movel"]["FJI"][2024] == 110
    assert set(finais[CHAVE_CORRECOES]) == {("BLR", "neet"), ("IND", "gini"), ("FJI", "movel")}
    with pytest.raises(ValueError):
        aplicar_correcoes(finais, [{"pais": "BLR", "indicador": "neet", "ano": 2024, "acao": "apagar", "motivo": "x"}])


def test_correcao_aparece_na_entrada_e_projecao_da_onu():
    from pipeline.montar import aplicar_correcoes
    fontes = {"projecao_desde": 2026, "perfis": {}, "rendimento": {"HIC": "alto"}, "sem_acesso_mercado": [],
              "indicadores": {"neet": {"fonte": "wb", "codigo": "SL.UEM.NEET.ZS"},
                              "tfr": {"fonte": "wb", "codigo": "SP.DYN.TFRT.IN", "projecao_desde": 2024}}}
    finais = aplicar_correcoes({"neet": {"BLR": {2022: 5.2, 2024: 65.7}}, "tfr": {"BLR": {2023: 1.4, 2025: 1.3}}},
                               [{"pais": "BLR", "indicador": "neet", "ano": 2024, "acao": "anular", "motivo": "erro"}])
    meta = {"iso3": "BLR", "nome": "Belarus", "regiao": "ECS", "rendimento": "HIC", "emprego": "IBRD"}
    meta["emprestimo"] = "IBRD"
    e = montar_pais(meta, 2025, finais, fontes, {})
    assert e["dados"]["neet"]["valor"] == 5.2 and "anulados" in e["dados"]["neet"]["correcao"]
    assert e["dados"]["tfr"]["tipo"] == "projecao"


def test_coligacao_que_combate_no_estrangeiro_nao_tem_conflito_no_pais(tmp_path):
    import csv as _csv
    import io as _io
    import zipfile as _zip
    from pipeline.eventos import ler_conflitos
    campos = ["year", "intensity_level", "type_of_conflict", "location", "side_a", "side_b"]
    linhas = [
        {"year": "2025", "intensity_level": "1", "type_of_conflict": "2",
         "location": "United Kingdom, United States of America, Yemen (North Yemen)",
         "side_a": "Government of United Kingdom, Government of United States of America",
         "side_b": "Government of Yemen (North Yemen)"},
        {"year": "2025", "intensity_level": "2", "type_of_conflict": "2", "location": "Iran, Israel",
         "side_a": "Government of Iran", "side_b": "Government of Israel"},
    ]
    buf = _io.StringIO()
    w = _csv.DictWriter(buf, fieldnames=campos)
    w.writeheader()
    w.writerows(linhas)
    z = tmp_path / "ucdp.zip"
    with _zip.ZipFile(z, "w") as zf:
        zf.writestr("ucdp.csv", buf.getvalue())
    nomes = {"united kingdom": "GBR", "iran": "IRN", "israel": "ISR"}
    dentro, _, fora = ler_conflitos(z, nomes)
    assert dentro["YEM"][2025] == "baixa_intensidade" and "USA" not in dentro and "GBR" not in dentro
    assert fora["USA"][2025] == fora["GBR"][2025] == "baixa_intensidade"
    assert dentro["IRN"][2025] == dentro["ISR"][2025] == "guerra"


def test_unioes_monetarias_estao_no_perfil_p2():
    p2 = set(FONTES["perfis"]["P2"])
    uemoa, cemac, eccu = {"BEN", "BFA", "CIV", "GNB", "MLI", "NER", "SEN", "TGO"}, \
        {"CMR", "CAF", "TCD", "COG", "GNQ", "GAB"}, {"ATG", "DMA", "GRD", "KNA", "LCA", "VCT"}
    euro = {"AUT", "BEL", "HRV", "CYP", "EST", "FIN", "FRA", "DEU", "GRC", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT",
            "NLD", "PRT", "SVK", "SVN", "ESP", "AND", "MCO", "SMR", "MNE", "XKX"}
    dolar = {"ECU", "SLV", "PAN", "TLS", "FSM", "MHL", "PLW", "PRI"}
    assert uemoa | cemac | eccu | euro | dolar <= p2


def test_validacao_apanha_limite_e_quebra():
    from pipeline.validar import anomalias
    finais = {"neet": {"BLR": {2020: 6.8, 2021: 5.5, 2022: 5.2, 2024: 65.7}}, "movel": {"FJI": {2024: 574.0}}}
    regras = {"limites": {"movel": [0, 250]}, "quebras": {"racio": 2.5, "minimo": 3, "indicadores": ["neet"]}}
    achadas = {(a["pais"], a["indicador"], a["verificacao"]) for a in anomalias(finais, {"BLR", "FJI"}, 2025, regras)}
    assert achadas == {("BLR", "neet", "quebra"), ("FJI", "movel", "limite")}


def test_dados_do_repositorio_passam_a_validacao_das_correcoes():
    from pipeline.__main__ import carregar_correcoes
    corr = carregar_correcoes()
    assert corr and all(c["acao"] in {"anular", "valor", "aviso"} and c.get("motivo") for c in corr)
    assert all(ind in FONTES["indicadores"] for c in corr for ind in (c.get("indicadores") or [c["indicador"]]))


def test_v72_divida_fx_automatica_e_excecoes():
    from pipeline.montar import CHAVE_QUOTA_FX, aplicar_regras_divida
    v72 = carregar_config(RAIZ / "config" / "v7.2.yaml")
    metas = [{"iso3": i} for i in ("GEO", "COL", "KAZ", "ARG", "BEN", "USA")]
    ents = [{"ano_referencia": 2025, "perfis": ["P1"] if m["iso3"] == "USA" else ["P2"] if m["iso3"] == "BEN" else ["P4"],
             "divida_predominante_fx": False} for m in metas]
    finais = {CHAVE_QUOTA_FX: {"GEO": {2024: 78}, "COL": {2024: 56}, "KAZ": {2025: 60}, "BEN": {2025: 77}, "USA": {2025: 90}}}
    aplicar_regras_divida(metas, ents, finais, FONTES, {}, v72)
    fx = {m["iso3"] for m, e in zip(metas, ents) if e["divida_predominante_fx"]}
    assert fx == {"GEO", "ARG"}                      # COL abaixo de 60; KAZ excluído; BEN (P2) e USA (P1) fora
    assert ents[4]["grupo_divida"] == "uniao_monetaria"
    ents2 = [dict(ents[0], divida_predominante_fx=False)]
    aplicar_regras_divida(metas[:1], ents2, finais, FONTES, {"GEO": {2025: {"divida_predominante_fx": False}}}, v72)
    assert ents2[0]["divida_predominante_fx"] is False      # declaração manual tem prioridade


# ---------------------------------------------------------------- mudança de ano (revisão de bugs de dez. 2026)

def test_declaracao_manual_mantem_se_enquanto_a_fonte_nao_tem_edicao_nova():
    from pipeline.eventos import juntar_eventos
    auto = {"GHA": {2025: {"default": "default", "nota_default": "estado de 2024 (última edição BoC–BoE)"},
                    2026: {"default": "default", "nota_default": "estado de 2024 (última edição BoC–BoE)",
                           "conflito": "nenhum", "nota_conflito": "estado de 2025 (última edição UCDP)"}},
            "BRA": {2026: {"default": "nenhum", "nota_default": "estado de 2024 (última edição BoC–BoE)"}}}
    manual = {"GHA": {2025: {"default": "nenhum", "nota_default": "revisto: reestruturação concluída"}}}
    e = juntar_eventos(auto, manual)
    assert e["GHA"][2025]["default"] == "nenhum"
    assert e["GHA"][2026]["default"] == "nenhum" and "declaração de 2025" in e["GHA"][2026]["nota_default"]
    assert e["GHA"][2026]["conflito"] == "nenhum" and e["BRA"][2026]["default"] == "nenhum"
    # com uma edição nova da fonte (nota sem “última edição”), vale o dado automático
    auto2 = {"GHA": {2026: {"default": "default", "nota_default": "credores privados externos: 2% do PIB"}}}
    assert juntar_eventos(auto2, manual)["GHA"][2026]["default"] == "default"


def test_base_de_eventos_cobre_o_ano_atual_para_todos_os_paises():
    """Sem isto, na atualização de janeiro todos os países ficavam “eventos de veto por declarar”."""
    import datetime as dt
    eventos = yaml.safe_load((RAIZ / "dados" / "eventos_auto.yaml").read_text(encoding="utf-8"))
    ano = dt.date.today().year - 1           # o ano que a atualização automática avalia
    paises = [k for k in eventos if not str(k).startswith("_")]
    assert paises and all({"conflito", "default"} <= set((eventos[i].get(ano) or {})) for i in paises)


def test_anos_limite_acompanham_a_data_de_hoje():
    import datetime as dt
    from pipeline.__main__ import carregar_fontes
    f = carregar_fontes()
    assert f["anos"][1] >= dt.date.today().year and f["projecao_desde"] >= dt.date.today().year


def test_validacao_avisa_fonte_de_eventos_desatualizada():
    from pipeline.validar import eventos_por_confirmar, fontes_desatualizadas
    ev = {"_cobertura": {"defaults_ate": 2024, "conflitos_ate": 2025},
          "UKR": {2026: {"conflito": "guerra", "nota_conflito": "estado de 2025 (última edição UCDP)",
                         "default": "default", "nota_default": "confirmado: x (declaração de 2025, mantida até haver dados novos)"}}}
    assert len(fontes_desatualizadas(ev, 2026)) == 1 and not fontes_desatualizadas(ev, 2025)
    assert {a["indicador"] for a in eventos_por_confirmar(ev, 2026)} == {"conflito", "default"}


# ---------------------------------------------------------------- v7.3: suicídio, pobreza multidimensional, outros dados

def test_v73_suicidio_entra_com_dado_de_quatro_anos():
    """A OMS publica o suicídio a cada 3–4 anos: na v7.3 um dado de 2021 conta em 2025 (antes era descartado)."""
    entrada = {"pais": "X", "iso3": "XXX", "regiao": "", "ano_referencia": 2025, "perfis": ["P4"],
               "grupo_rendimento": "alto", "acesso_mercado": True, "divida_predominante_fx": False,
               "eventos": {"conflito": "nenhum", "default": "nenhum"}, "teste_funcionalidade": {},
               "dados": {"suicidio": {"valor": 8.0, "tipo": "observado", "ano": 2021, "fonte": "OMS"}}}

    def estado(versao):
        r = analisar(entrada, carregar_config(RAIZ / "config" / f"{versao}.yaml"))
        return next(f.estado for bl in r["blocos"] for l in bl.linhas for f in l.folhas if f.id == "suicidio")
    assert estado("v7.2") == "excluido" and estado("v7.3") == "ok"


def test_versoes_antigas_ignoram_a_pobreza_multidimensional():
    for v in ("v6.7", "v6.9", "v7.0", "v7.1", "v7.2"):
        assert "pobreza_multidim" in carregar_config(RAIZ / "config" / f"{v}.yaml")["ignorar_dados"], v
    assert carregar_config(RAIZ / "config" / "v7.6.yaml")["ignorar_dados"] == []


def test_outros_dados_nao_entram_na_nota():
    from pipeline.montar import CHAVE_OUTROS, outros_dados
    fontes = {"outros": {"carga_fiscal": {"fonte": "wb", "codigo": "GC.TAX.TOTL.GD.ZS", "nome": "Impostos",
                                          "unidade": "% do PIB"}}}
    finais = {CHAVE_OUTROS: {"carga_fiscal": {"PRT": {2015: 20.0, 2024: 22.3, 2026: 23.0}}}}
    o = outros_dados("PRT", 2025, finais, fontes)
    assert o["carga_fiscal"]["valor"] == 22.3 and o["carga_fiscal"]["ano"] == 2024     # não usa o ano seguinte
    assert outros_dados("PRT", 2040, finais, fontes) == {}                              # demasiado antigo
    assert any(s["codigo"] == "GC.TAX.TOTL.GD.ZS" for s in series_necessarias({"indicadores": {}, **fontes}))


def test_v76_alternativa_dos_juros_so_quando_falta_o_fmi():
    from pipeline.montar import CHAVE_ALTERNATIVAS
    meta = {"iso3": "XXX", "nome": "Teste", "regiao": "R", "rendimento": "UMC", "emprestimo": "IBD"}
    finais = {ind: {} for ind in FONTES["indicadores"]}
    finais[CHAVE_ALTERNATIVAS] = {"juros_receita": {"XXX": {2024: 7.0}}}
    sem = montar_pais(meta, 2025, finais, FONTES, {})                      # versões antigas: não usam a alternativa
    assert "juros_receita" not in sem["dados"]
    e = montar_pais(meta, 2025, finais, FONTES, {}, {"juros_receita"})
    assert e["dados"]["juros_receita"]["valor"] == 7.0 and e["dados"]["juros_receita"]["tipo"] == "substituicao"
    assert "GC.XPN.INTP.RV.ZS" in e["dados"]["juros_receita"]["fonte"]
    finais["juros_receita"] = {"XXX": {2023: 12.0}}                       # FMI só 1 ano mais antigo: fica o FMI
    e = montar_pais(meta, 2025, finais, FONTES, {}, {"juros_receita"})
    assert e["dados"]["juros_receita"]["valor"] == 12.0
    finais["juros_receita"] = {"XXX": {2021: 12.0}}                       # FMI 3 anos mais antigo: usa o BM
    e = montar_pais(meta, 2025, finais, FONTES, {}, {"juros_receita"})
    assert e["dados"]["juros_receita"]["valor"] == 7.0


def test_v76_versoes_antigas_ignoram_o_spi():
    for v in ["v6.7", "v6.9", "v7.0", "v7.1", "v7.2", "v7.3", "v7.4", "v7.5"]:
        assert "pefa" in carregar_config(RAIZ / "config" / f"{v}.yaml")["ignorar_dados"], v
    c = carregar_config(RAIZ / "config" / "v7.6.yaml")
    assert "pefa" not in c["ignorar_dados"] and c["usar_alternativas"] == ["juros_receita"]


def test_v77_dados_novos_so_na_v77():
    novos = {"vacinacao", "medicos", "conclusao_primario", "cozinha_limpa"}

    def folhas(c):
        return {f for b in c["blocos"].values() for lid, l in b["indicadores"].items()
                for f in (l["sub"] if "sub" in l else {lid: l})}
    assert novos <= folhas(carregar_config(RAIZ / "config" / "v7.7.yaml"))
    assert not novos & folhas(carregar_config(RAIZ / "config" / "v7.6.yaml"))    # versões antigas não mudam


def test_ilo_filtra_e_usa_mediana(monkeypatch):
    import io
    from pipeline import baixar
    texto = ("ref_area,source,indicator,sex,classif1,time,obs_value\n"
             "PRT,A,X,SEX_T,CUR_TYPE_PPP,2024,2000\nPRT,B,X,SEX_T,CUR_TYPE_PPP,2024,2200\n"
             "PRT,A,X,SEX_F,CUR_TYPE_PPP,2024,1800\nPRT,A,X,SEX_T,CUR_TYPE_LCU,2024,1500\nX1,A,X,SEX_T,CUR_TYPE_PPP,2024,9\n")

    class R(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False
    monkeypatch.setattr(baixar.urllib.request, "urlopen", lambda *a, **k: R(texto.encode()))
    s = baixar._baixar_ilo({"fonte": "ilo", "codigo": "X", "filtro": {"sex": "SEX_T", "classif1": "CUR_TYPE_PPP"}},
                           (2000, 2026))
    assert s == {"PRT": {2024: 2100.0}}


def test_outros_esconde_valores_implausiveis():
    from pipeline.montar import CHAVE_OUTROS, outros_dados
    fontes = {"outros": {"salario_minimo": {"fonte": "ilo", "codigo": "X", "minimo": 100},
                         "salario_medio": {"fonte": "ilo", "codigo": "Y"}}}
    finais = {CHAVE_OUTROS: {"salario_minimo": {"URY": {2024: 63.0}}, "salario_medio": {"URY": {2024: 1636.0}}}}
    o = outros_dados("URY", 2025, finais, fontes)
    assert "salario_minimo" not in o and o["salario_medio"]["valor"] == 1636.0


def test_v78_governacao_a_meio_da_tabela_vale_50():
    from motor.escalas import pontuar
    c = carregar_config(RAIZ / "config" / "v7.8.yaml")
    sub = c["blocos"]["F2"]["indicadores"]["governanca"]["sub"]
    assert abs(pontuar(50, sub["wgi_cc"]["escala"]) - 50) < 1e-9
    tetos = {t["bloco"]: t["limiar"] for t in c["teto_instituicoes"]}
    assert tetos == {"F2": 35, "H": 25}
    antiga = carregar_config(RAIZ / "config" / "v7.7.yaml")        # versões antigas não mudam
    assert antiga["blocos"]["F2"]["indicadores"]["governanca"]["sub"]["wgi_cc"]["escala"]["vermelho"] == 30


def test_v79_dados_novos_so_na_v79():
    novos = {"informalidade_oit", "refugiados", "mulheres_lei"}

    def folhas(c):
        return {f for b in c["blocos"].values() for lid, l in b["indicadores"].items()
                for f in (l["sub"] if "sub" in l else {lid: l})}
    v79 = carregar_config(RAIZ / "config" / "v7.9.yaml")
    assert novos <= folhas(v79) and "informalidade" not in folhas(v79)
    assert "informalidade_oit" in v79["usar_alternativas"] and "informalidade_oit" in v79["imputacao"]["indicadores"]
    assert not novos & folhas(carregar_config(RAIZ / "config" / "v7.8.yaml"))     # versões antigas não mudam


def test_percentagem_e_contexto_derivado():
    from pipeline.montar import CHAVE_OUTROS, DERIVADOS, outros_dados
    assert DERIVADOS["percentagem"]({"parte": {2024: 2.0, 2025: 5.0}, "total": {2024: 100.0}}) == {2024: 2.0}
    fontes = {"outros": {"mp": {"derivado": "soma", "series": {"a": {"fonte": "wb", "codigo": "A"}, "b": {"fonte": "wb", "codigo": "B"}},
                                "nome": "x", "unidade": "%"}}}
    finais = {CHAVE_OUTROS: {"mp": {"PRT": {2024: 30.0}}}}
    assert outros_dados("PRT", 2025, finais, fontes)["mp"]["valor"] == 30.0


def test_versao_em_uso_documentada():
    """A versão do site tem data de vigência e notas de alteração (o documento técnico lê-as)."""
    from pipeline.__main__ import CONFIG_PADRAO
    versao = CONFIG_PADRAO.removesuffix(".yaml")
    datas = yaml.safe_load((RAIZ / "docs" / "versoes.yaml").read_text(encoding="utf-8"))
    assert datas[versao]["data"] and datas[versao]["resumo"]
    assert (RAIZ / "docs" / f"alteracoes_{versao}.md").exists()


def test_decomposicao_soma_a_nota():
    from pipeline.documento import decomposicao, escala_txt
    f = RAIZ / "dados" / "auto" / "2025" / "BRA.yaml"          # gerado por “python -m pipeline baixar”
    if not f.exists():
        pytest.skip("sem dados baixados")
    entrada = yaml.safe_load(f.read_text(encoding="utf-8"))
    r = analisar(entrada, carregar_config(RAIZ / "config" / "v7.9.yaml"))
    linhas, composto, pen, score = decomposicao(r)
    assert abs(composto - pen - score) < 1e-9
    assert escala_txt({"tipo": "banda", "verde": 5, "vermelho": 10}) == "≤ 5 → 100; ≥ 10 → 0"
    assert escala_txt({"tipo": "banda", "verde": 22, "vermelho": 17}) == "≥ 22 → 100; ≤ 17 → 0"


def test_porque_classe_e_limites_em_o_que_mudou():
    from pipeline import site
    from pipeline.paginas_extra import mudancas
    site.ROT_VETOS.update({"Dívida pública/PIB acima do limiar e crescente": "dívida pública alta e subindo"})
    assert site.porque_classe("Moderado", 69.4, []) == ""
    assert "alertas graves: dívida pública alta e subindo e x" in site.porque_classe(
        "Crítico", 64.7, ["Dívida pública/PIB acima do limiar e crescente", "x"])
    assert "limite de classe" in site.porque_classe("Moderado", 80, [])
    assert site.porque_classe("Intermediário", 63.4, ["Dívida pública/PIB acima do limiar e crescente"]).startswith(
        "pela nota seria Moderado; alerta grave: dívida pública alta e subindo")
    v = "Dívida pública/PIB acima do limiar e crescente"
    antes = {"JOR": {"score": "55.6", "classe_final": "Intermediário", "vetos_macro": v}}
    depois = {"JOR": {"score": "54.6", "classe_final": "Frágil", "vetos_macro": v}}
    m = mudancas(antes, depois, {v: "dívida pública alta e subindo"})[0]
    assert m["razoes"][:2] == ["a nota desceu abaixo de 55, o limite de Moderado",
                               "mantém o alerta grave “dívida pública alta e subindo”, que baixa a classe"]


def test_frases_simples_e_duas_leituras():
    from pipeline import site
    assert site.frase_leigo("emp", 0.1, "bom") == "a moeda está estável"
    assert site.frase_leigo("juros_receita", 18.5, "fraco") == "de cada 100 cobrados pelo Estado, 18 vão para juros da dívida"
    assert site.frase_leigo("saldo_fiscal", -0.1, "bom").startswith("sem contar os juros, o orçamento está quase")
    assert site.frase_leigo("emp", "x", "bom") == "" and site.frase_leigo("desconhecido", 1, "bom") == ""
    f = RAIZ / "dados" / "auto" / "2025" / "BRA.yaml"
    if not f.exists():
        pytest.skip("sem dados baixados")
    r = analisar(yaml.safe_load(f.read_text(encoding="utf-8")), carregar_config(RAIZ / "config" / "v7.9.yaml"))
    lt = site.leituras(r)
    assert min(lt["eco"], lt["soc"]) <= r["score"] <= max(lt["eco"], lt["soc"])    # a nota fica entre as duas


def test_imprensa_vdem_e_recurso_rsf():
    from pipeline.montar import _imprensa_vdem, _rsf_para_vdem
    s = {"censura": {2025: 2.0, 2024: 1.0}, "assedio": {2025: 1.0}, "autocensura": {2025: 0.0}}
    assert _imprensa_vdem(s) == {2025: 65.0}                 # 50 + 15 × média(2, 1, 0); 2024 incompleto fica de fora
    assert _imprensa_vdem({"censura": {1: 9}, "assedio": {1: 9}, "autocensura": {1: 9}}) == {1: 100.0}
    r = _rsf_para_vdem({"rsf": {2021: 10.0, 2020: 95.0}})
    assert round(r[2021], 2) == 85.24 and r[2020] == 0.0     # RSF baixo = imprensa livre; limitado a 0–100


def test_nota_arredondada_nao_atravessa_limite_de_classe():
    from pipeline import arredondar_nota
    from pipeline.site import _nota
    assert arredondar_nota(74.96) == 74.9 and arredondar_nota(75.04) == 75.0 and arredondar_nota(62.36) == 62.4
    assert arredondar_nota(None) is None
    assert _nota(54.6) == "54,6" and _nota(55.0) == "55" and _nota(68.8) == "69" and _nota(39.5) == "39,5"
