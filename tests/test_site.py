"""Testes do gerador do site (conversão de markdown)."""
import pytest
from pipeline.markdown_html import md_para_html
from pipeline.site import selo


def test_tabela_e_barra():
    h = md_para_html("| A | B |\n|---|---|\n| 1 | `██░░` |")
    assert "<table>" in h and 'style="width:50%"' in h


def test_links_dos_paises_e_negrito():
    h = md_para_html("Ver [Brasil](paises/BRA.md) e **isto**.")
    assert 'href="BRA.html"' in h and "<strong>isto</strong>" in h


def test_codigo_em_varias_linhas_do_paragrafo():
    assert "<code>a b</code>" in md_para_html("x `a\nb` y")


def test_selo_com_duas_saidas():
    assert selo("Moderado / Intermediário").count("selo-") == 2


# ---------------------------------------------------------------- O que mudou, margem, fila de revisão, CSV

import csv
import pathlib

import yaml

from pipeline import paginas_extra as px
from pipeline.site import margem_txt

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def _linha(iso, score, classe, vetos="", **blocos):
    return {"iso3": iso, "score": str(score), "classe_final": classe, "vetos_macro": vetos, "vetos_existenciais": "",
            **{f"bloco_{b}": str(v) for b, v in blocos.items()}}


def test_mudancas_com_razoes():
    antes = {"AAA": _linha("AAA", 50, "Intermediário", "Default / debt distress", C=40),
             "BBB": _linha("BBB", 60, "Moderado", C=50),
             "CCC": _linha("CCC", 70, "Moderado")}
    depois = {"AAA": _linha("AAA", 58, "Moderado", C=55),
              "BBB": _linha("BBB", 61, "Moderado", C=51),          # variação pequena: não aparece
              "CCC": _linha("CCC", "", "Indeterminada — dados insuficientes")}
    ms = {m["iso3"]: m for m in px.mudancas(antes, depois, {"Default / debt distress": "default da dívida"})}
    assert set(ms) == {"AAA", "CCC"}
    a = ms["AAA"]
    assert (a["classe_antes"], a["classe_depois"], a["sentido"]) == ("Intermediário", "Moderado", 1)
    assert "deixou de ter o alerta grave: default da dívida" in a["razoes"]
    assert any(r.startswith("Contas do Estado +15") for r in a["razoes"])
    assert ms["CCC"]["razoes"] == ["deixou de ter dados suficientes para uma nota"]


def test_mudancas_ano_le_o_historico(tmp_path):
    f = tmp_path / "historico.csv"
    f.write_text("iso3,ano,score,classe,vetos\nAAA,2024,30,Crítico,Conflito armado ativo\nAAA,2025,31,Frágil,\n",
                 encoding="utf-8")
    (m,) = px.mudancas_ano(f, 2025, {"Conflito armado ativo": "guerra"})
    assert m["sentido"] == 1 and m["razoes"] == ["deixou de ter o alerta grave: guerra"]


def test_guardar_anterior_so_quando_muda(tmp_path, monkeypatch):
    from pipeline import __main__ as pm
    monkeypatch.setattr(pm, "RAIZ", tmp_path)
    linhas = [{"iso3": "AAA", "score": 50.0}]
    with open(tmp_path / "resumo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["iso3", "score"])
        w.writeheader()
        w.writerows(linhas)
    (tmp_path / "ranking.md").write_text("# Ranking automático — ano de referência 2025 (método v7.2)\n", encoding="utf-8")
    pm.guardar_anterior(tmp_path, linhas)                     # igual: não guarda
    assert not (tmp_path / "resumo_anterior.csv").exists()
    pm.guardar_anterior(tmp_path, [{"iso3": "AAA", "score": 55.0}])
    assert "50.0" in (tmp_path / "resumo_anterior.csv").read_text(encoding="utf-8")
    assert yaml.safe_load((tmp_path / "resumo_anterior.yaml").read_text(encoding="utf-8"))["versao"] == "7.2"


def test_margem_da_nota():
    r = {"monte_carlo": {"p05": 61.6, "p95": 64.2, "nota": "", "probabilidades": {"Moderado": 0.4, "Intermediário": 0.6}}}
    t = margem_txt(r, "Moderado")
    assert "entre 62 e 64" in t and "40% de probabilidade de ser Moderado" in t
    assert margem_txt({}, "Moderado") == ""


def test_margem_monte_carlo_centrada_na_nota():
    """Com os dados faltantes “ignorados”, a margem fica à volta da nota central (não puxada para 50)."""
    from motor import analisar, carregar_config
    cfg = carregar_config(RAIZ / "config" / "v7.2.yaml")
    cfg["monte_carlo"].update({"ativo": True, "simulacoes": 200, "excluidos": "ignorar"})
    f = RAIZ / "dados" / "auto" / "2025" / "DNK.yaml"
    if not f.exists():
        pytest.skip("sem dados/auto (correr `python -m pipeline correr --ano 2025`)")
    entrada = yaml.safe_load(f.read_text(encoding="utf-8"))
    for ind in cfg.get("ignorar_dados") or []:          # como em montar_ano
        entrada["dados"].pop(ind, None)
    r = analisar(entrada, cfg)
    assert r["monte_carlo"]["p05"] - 0.5 <= r["score"] <= r["monte_carlo"]["p95"] + 0.5


def test_fila_de_revisao_nao_indexada_e_com_modelo():
    c = [{"pais": "MOZ", "indicador": "default", "ano": 2026, "verificacao": "evento", "valor": "default",
          "detalhe": "estado de 2024 (última edição BoC–BoE)"}]
    h = px.pagina_revisao([(2026, c, ["Defaults soberanos: edição antiga"])], {"MOZ": "Moçambique"})
    assert 'name="robots" content="noindex"' in h
    assert "Moçambique" in h and "MOZ:\n  2026: {default: default" in h and "edição antiga" in h


def test_descargas_csv(tmp_path):
    linhas = [{"iso3": "AAA", "nome_pt": "Aaa", "regiao_pt": "R", "rend_pt": "Alto", "pos": 1, "score": "70.0",
               "classificado": True, "classe_final": "Moderado", "fit_share": "78.0", "vetos_existenciais": "",
               "vetos_macro": "", **{f"bloco_{b}": "60.0" for b in px.AREAS}}]
    entradas = {"AAA": {"dados": {"inflacao_ipc": {"valor": 3.2, "ano": 2025, "tipo": "projecao", "fonte": "FMI"}}}}
    links = px.escrever_csvs(tmp_path, linhas, {"AAA": [(2024, 69.0, "Moderado")]}, entradas, {"AAA": (68.0, 71.0)}, 2025)
    with open(tmp_path / links["paises"], encoding="utf-8-sig") as f:
        (p,) = list(csv.DictReader(f))
    assert p["nota_min_provavel"] == "68.0" and p["classe"] == "Moderado"
    with open(tmp_path / "dados" / "paises" / "AAA.csv", encoding="utf-8-sig") as f:
        (i,) = list(csv.DictReader(f))
    assert i["descricao"] == "Inflação" and i["tipo"] == "projeção"


# ---------------------------------------------------------------- v7.4: resumo por regras e alerta de crédito rápido

from pipeline.site import _variacao, resumo_texto


def test_variacao_evita_a_pandemia():
    pts = [(2019, 50.0), (2020, 30.0), (2021, 35.0), (2025, 60.0)]
    assert _variacao(pts, 2025) == (2019, 10.0)          # o ano de partida seria 2020: usa 2019
    assert _variacao([(2023, 50.0), (2025, 60.0)], 2025) is None   # sem dado perto do ano de partida


def _r_resumo(base="Moderado", final="Moderado", vetos=()):
    return {"ano_referencia": 2025, "classificacao": [{"base": base, "final": final, "apos_teto": base}],
            "central": {"blocos": {"A": {"ajustado": 80.0}, "C": {"ajustado": 40.0}, "E": {"ajustado": 60.0}}},
            "vetos": [{"id": v, "nome": v, "estado": "acionado", "categoria": "macro"} for v in vetos]}


def test_resumo_regiao_areas_e_tendencia():
    l = {"nome_pt": "Aaa", "score": "62.0", "classe_final": "Moderado", "regiao_pt": "Europa e Ásia Central"}
    hist = [(2019, 50.0, "Intermediário"), (2025, 62.0, "Moderado")]
    t = resumo_texto(l, _r_resumo(), hist, {"score": 70.0}, {"A": [(2019, 50.0), (2025, 80.0)]})
    assert "Com nota 62, fica 8 pontos abaixo da média da Europa e Ásia Central (70)." in t
    assert "A área mais forte é economia e produção (80); a mais fraca, contas do Estado (40)." in t
    assert "Desde 2019 (antes da pandemia), a nota subiu 12 pontos, sobretudo em economia e produção (+30)." in t


def test_resumo_explica_classe_baixada_por_alerta():
    l = {"nome_pt": "Aaa", "score": "62.0", "classe_final": "Intermediário", "regiao_pt": "África Subsaariana"}
    t = resumo_texto(l, _r_resumo("Moderado", "Intermediário", ["inflacao"]), [], {"score": 62.0})
    assert t.startswith("Pela nota (62) seria Moderado, mas fica em <strong>Intermediário</strong> por causa de um "
                        "alerta grave: inflação muito alta.")
    assert "A nota está em linha com a média da África Subsaariana" in t


def test_risco_bancario_niveis_e_idade():
    from pipeline.risco_bancario import calcular
    d = {"credit_gap": {"valor": 12.0, "ano": 2024}, "credito_privado": {"valor": 130.0, "valor_5a": 100.0, "ano": 2024},
         "divida_familias": {"valor": 30.0, "ano": 2024}}
    r = calcular(d, 2025)
    assert r["nivel"] == "alto" and len(r["sinais"]) == 4 and r["indice"] == 75.0     # 100, 100, 100, 0
    assert calcular({"credit_gap": {"valor": 12.0, "ano": 2024}}, 2025) is None            # só um sinal
    velho = {k: {**v, "ano": 2019} for k, v in d.items()}
    assert calcular(velho, 2025) is None                                                  # dados antigos não contam
    baixo = calcular({"credit_gap": {"valor": -3.0, "ano": 2025}, "capital_bancario": {"valor": 13.0, "ano": 2025}}, 2025)
    assert baixo["nivel"] == "baixo" and baixo["indice"] == 0


def test_risco_bancario_na_ficha_e_significado_da_classe():
    from pipeline import site
    site.CALIBRACAO.clear()
    site.CALIBRACAO.update({"classe": {"Forte": (0.8, 490), "Moderado": (5.2, 1054), "Crítico": (35.1, 57)},
                            "rb": {"baixo": (1.8, 984), "alto": (15.7, 287)}, "anos": (2005, 2021), "anos_rb": (2005, 2014)})
    h = site.risco_bancario_html({"indice": 60.0, "nivel": "alto", "sinais": [
        {"nome": "Dívida das famílias", "valor": 100.1, "ano": 2024, "risco": 100.0, "formato": "{v}% do PIB"}]}, "Canadá")
    assert "Alto" in h and "16 em cada 100" in h and "baixo: 2 em cada 100" in h and "em zona de risco" in h
    assert "não conta para a nota" in h
    assert "Sem dados de crédito" in site.risco_bancario_html(None, "Somália")
    t = site.significado_classe("Moderado")
    assert "5 em cada 100" in t and "Forte: 1 em cada 100" in t and "Crítico: 35 em cada 100" in t
    site.CALIBRACAO.clear()


def test_mudancas_razoes_no_sentido_certo():
    rot = {"Inflação": "inflação muito alta"}
    a = {"YEM": {"iso3": "YEM", "score": "27", "classe_final": "Frágil", "vetos_macro": "Inflação"},
         "LUX": {"iso3": "LUX", "score": "76", "classe_final": "Forte", "vetos_macro": ""}}
    d = {"YEM": {"iso3": "YEM", "score": "24", "classe_final": "Crítico", "vetos_macro": ""},
         "LUX": {"iso3": "LUX", "score": "72", "classe_final": "Moderado", "vetos_macro": ""}}
    ms = {m["iso3"]: m for m in px.mudancas(a, d, rot)}
    assert ms["YEM"]["sentido"] == -1
    assert not any("deixou de ter" in r for r in ms["YEM"]["razoes"])         # perder um alerta não explica descer
    assert "a nota desceu abaixo de 25, o limite de Frágil" in ms["YEM"]["razoes"]
    assert "a nota desceu abaixo de 75, o limite de Forte" in ms["LUX"]["razoes"]


def test_alerta_divida_diz_se_esta_acima_ou_perto():
    from pipeline.site import alerta_txt
    acima = alerta_txt({"id": "divida", "nome": "x", "valor": 124.4, "limiar": 90.0, "nota": "variação 5 anos -8 p.p."})
    assert "acima do nível preocupante" in acima and "124%" in acima and "seguro" not in acima
    perto = alerta_txt({"id": "divida", "nome": "x", "valor": 89.7, "limiar": 90.0, "nota": ""})
    assert "perto do nível preocupante" in perto and "89,7%" in perto
