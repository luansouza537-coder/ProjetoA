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
