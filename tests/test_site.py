"""Testes do gerador do site (conversão de markdown)."""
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
    assert selo("Moderado / Intermédio").count("selo-") == 2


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
    antes = {"AAA": _linha("AAA", 50, "Intermédio", "Default / debt distress", C=40),
             "BBB": _linha("BBB", 60, "Moderado", C=50),
             "CCC": _linha("CCC", 70, "Moderado")}
    depois = {"AAA": _linha("AAA", 58, "Moderado", C=55),
              "BBB": _linha("BBB", 61, "Moderado", C=51),          # variação pequena: não aparece
              "CCC": _linha("CCC", "", "Indeterminada — dados insuficientes")}
    ms = {m["iso3"]: m for m in px.mudancas(antes, depois, {"Default / debt distress": "default da dívida"})}
    assert set(ms) == {"AAA", "CCC"}
    a = ms["AAA"]
    assert (a["classe_antes"], a["classe_depois"], a["sentido"]) == ("Intermédio", "Moderado", 1)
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
    r = {"monte_carlo": {"p05": 61.6, "p95": 64.2, "nota": "", "probabilidades": {"Moderado": 0.4, "Intermédio": 0.6}}}
    t = margem_txt(r, "Moderado")
    assert "entre 62 e 64" in t and "40% de probabilidade de ser Moderado" in t
    assert margem_txt({}, "Moderado") == ""


def test_margem_monte_carlo_centrada_na_nota():
    """Com os dados em falta «ignorados», a margem fica à volta da nota central (não puxada para 50)."""
    from motor import analisar, carregar_config
    cfg = carregar_config(RAIZ / "config" / "v7.2.yaml")
    cfg["monte_carlo"].update({"ativo": True, "simulacoes": 200, "excluidos": "ignorar"})
    entrada = yaml.safe_load((RAIZ / "dados" / "auto" / "2025" / "DNK.yaml").read_text(encoding="utf-8"))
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
