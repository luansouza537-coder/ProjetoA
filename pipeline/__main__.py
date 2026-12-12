"""Pipeline de dados automático.

    python -m pipeline baixar                 # descarrega (ou atualiza com --forcar) as séries para cache/
    python -m pipeline correr --ano 2025      # monta os ficheiros de todos os países e corre o motor
    python -m pipeline correr --ano 2025 --paises BRA MEX PRT
"""
from __future__ import annotations

import argparse
import csv
import pathlib
import sys

import yaml

from motor import analisar, carregar_config
from motor.motor import classificar
from motor.relatorio import gerar_markdown, n

from .baixar import baixar_paises, baixar_serie, chave, series_necessarias
from .montar import montar_pais, series_do_indicador

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CACHE = RAIZ / "cache"


def _carregar(forcar=False):
    fontes = yaml.safe_load((RAIZ / "pipeline" / "fontes.yaml").read_text(encoding="utf-8"))
    anos = tuple(fontes["anos"])
    paises = baixar_paises(CACHE, forcar)
    brutos = {}
    series = series_necessarias(fontes)
    for i, s in enumerate(series, 1):
        print(f"  [{i}/{len(series)}] {s['fonte']} {s['codigo']}", file=sys.stderr)
        brutos[chave(s)] = baixar_serie(s, anos, CACHE, forcar)
    return fontes, paises, brutos


def _linha_resumo(meta, entrada, r, cfg):
    if r["score"] is not None and not (r["motivo_condicional"] and "dados insuficientes" in r["motivo_condicional"]):
        prov = classificar(r["score"], r["central"]["blocos"], r["n_macro"], 0, "funcional", cfg)[0]["final"]
    else:
        prov = "Indeterminada — dados insuficientes"
    final = (r["classificacao"][0]["final"] if r["classificacao"] else "Indeterminada — " + r["motivo_condicional"])
    blocos = r["central"]["blocos"]
    return {
        "iso3": meta["iso3"], "pais": meta["nome"], "regiao": meta["regiao"],
        "perfis": "+".join(entrada["perfis"]), "rendimento": entrada["grupo_rendimento"],
        "score": None if r["score"] is None else round(r["score"], 1),
        "classe_provisoria": prov, "classe_final": final,
        "fit_share": round(r["fit_share"], 0),
        "vetos_macro": "; ".join(v["nome"] for v in r["vetos"] if v["estado"] == "acionado" and v["categoria"] == "macro"),
        "alertas": "; ".join(v["nome"] for v in r["vetos"] if v["alerta"]),
        "indicadores_automaticos": len(entrada["dados"]),
        **{f"bloco_{b}": (None if blocos.get(b, {}).get("ajustado") is None else round(blocos[b]["ajustado"], 1))
           for b in ["A", "B", "C", "D", "E", "F1", "F2", "G", "H"]},
    }


def _ranking_md(linhas, ano, cfg):
    ok = sorted([l for l in linhas if l["score"] is not None and "dados insuficientes" not in l["classe_provisoria"]],
                key=lambda l: -l["score"])
    fora = [l for l in linhas if l not in ok]
    out = [f"# Ranking automático — ano de referência {ano} (método v{cfg['versao']})", "",
           "Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**",
           "",
           "- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.",
           "- **Classe provisória** = classe após os vetos macro. Os vetos existenciais (conflito armado, default) "
           "ainda não estão declarados (`dados/eventos.yaml`), por isso a classe final fica indeterminada até lá.",
           "- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.",
           "",
           "| # | País | Score | Classe provisória | Fit share | Vetos macro | Alertas |",
           "|---|---|---|---|---|---|---|"]
    for i, l in enumerate(ok, 1):
        out.append(f"| {i} | [{l['pais']}](paises/{l['iso3']}.md) | {n(l['score'])} | {l['classe_provisoria']} | "
                   f"{n(l['fit_share'], 0)}% | {l['vetos_macro']} | {l['alertas']} |")
    if fora:
        out += ["", f"## Sem dados suficientes ({len(fora)})", "",
                ", ".join(f"{l['pais']}" for l in sorted(fora, key=lambda l: l["pais"]))]
    contagem = {}
    for l in ok:
        contagem[l["classe_provisoria"]] = contagem.get(l["classe_provisoria"], 0) + 1
    out[4:4] = ["**Distribuição:** " + " · ".join(f"{c} {contagem.get(c, 0)}" for c in
                                                 ["Forte", "Moderado", "Intermédio", "Frágil", "Crítico"]), ""]
    return "\n".join(out) + "\n"


def correr(ano: int, config: str, apenas: list[str] | None, forcar: bool):
    cfg = carregar_config(config)
    fontes, paises, brutos = _carregar(forcar)
    if apenas:
        paises = [p for p in paises if p["iso3"] in apenas]
    isos = {p["iso3"] for p in baixar_paises(CACHE)}
    finais = {ind: series_do_indicador(spec, brutos, isos) for ind, spec in fontes["indicadores"].items()}
    ev_f = RAIZ / "dados" / "eventos.yaml"
    eventos = (yaml.safe_load(ev_f.read_text(encoding="utf-8")) or {}) if ev_f.exists() else {}

    pasta_dados = RAIZ / "dados" / "auto" / str(ano)
    pasta_res = RAIZ / "resultados" / str(ano)
    (pasta_res / "paises").mkdir(parents=True, exist_ok=True)
    pasta_dados.mkdir(parents=True, exist_ok=True)
    linhas = []
    for meta in paises:
        entrada = montar_pais(meta, ano, finais, fontes, eventos)
        (pasta_dados / f"{meta['iso3']}.yaml").write_text(
            yaml.safe_dump(entrada, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
        r = analisar(entrada, cfg)
        (pasta_res / "paises" / f"{meta['iso3']}.md").write_text(gerar_markdown(r, cfg), encoding="utf-8")
        linhas.append(_linha_resumo(meta, entrada, r, cfg))

    with open(pasta_res / "resumo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(sorted(linhas, key=lambda l: (l["score"] is None, -(l["score"] or 0))))
    (pasta_res / "ranking.md").write_text(_ranking_md(linhas, ano, cfg), encoding="utf-8")
    print(f"{len(linhas)} países · resultados em {pasta_res}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pipeline")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("baixar")
    b.add_argument("--forcar", action="store_true", help="ignorar a cache e descarregar tudo outra vez")
    c = sub.add_parser("correr")
    c.add_argument("--ano", type=int, required=True)
    c.add_argument("--config", default=str(RAIZ / "config" / "v6.7.yaml"))
    c.add_argument("--paises", nargs="*")
    c.add_argument("--forcar", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "baixar":
        _carregar(a.forcar)
        print("Séries em cache/")
    else:
        correr(a.ano, a.config, a.paises, a.forcar)
    return 0


if __name__ == "__main__":
    sys.exit(main())
