"""Pipeline de dados automático.

    python -m pipeline baixar                 # descarrega (ou atualiza com --forcar) as séries para cache/
    python -m pipeline eventos                # constrói dados/eventos_auto.yaml e resultados/crises.csv
    python -m pipeline correr --ano 2025      # monta os ficheiros de todos os países e corre o motor
    python -m pipeline correr --ano 2025 --paises BRA MEX PRT
    python -m pipeline backtest --de 2005 --ate 2021   # o score antecipa as crises seguintes?
    python -m pipeline validar --ano 2025     # procura dados impossíveis, quebras de série e fontes contraditórias
    python -m pipeline site                   # gera o site estático em site/ (publicado pela Vercel)
    python -m pipeline pacote --ano 2025      # pacote de reprodução (dados brutos + código + resultados) num .zip
    python -m pipeline verificar --ano 2025   # refaz o cálculo com os dados da cache e compara com o publicado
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
from .montar import calcular_finais, montar_ano

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CACHE = RAIZ / "cache"
CONFIG_PADRAO = "v8.0.yaml"          # versão oficial do método usada por omissão
ANO_HOJE: int | None = None          # «ano atual» dos dados; fixado por `verificar` para reproduzir um pacote antigo


def carregar_fontes() -> dict:
    """pipeline/fontes.yaml com os anos-limite atualizados pela data de hoje (não ficam presos a um ano fixo):
    descarrega até ao ano atual e trata como Projeção os valores do FMI do ano atual em diante."""
    import datetime as dt
    fontes = yaml.safe_load((RAIZ / "pipeline" / "fontes.yaml").read_text(encoding="utf-8"))
    hoje = ANO_HOJE or dt.date.today().year
    fontes["anos"] = [fontes["anos"][0], max(int(fontes["anos"][1]), hoje)]
    fontes["projecao_desde"] = max(int(fontes["projecao_desde"]), hoje)
    return fontes


def _carregar(forcar=False):
    fontes = carregar_fontes()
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
        prov = classificar(r["score"], r["central"]["blocos"], r["n_macro"], 0, "funcional", cfg,
                               r["fit_share"])[0]["final"]
    else:
        prov = "Indeterminada — dados insuficientes"
    if r["classificacao"]:   # Estado por declarar com veto existencial: «funcional / não funcional»
        final = " / ".join(dict.fromkeys(c["final"] for c in r["classificacao"]))
    else:
        final = "Indeterminada — " + r["motivo_condicional"]
    blocos = r["central"]["blocos"]
    return {
        "iso3": meta["iso3"], "pais": meta["nome"], "regiao": meta["regiao"],
        "perfis": "+".join(entrada["perfis"]), "rendimento": entrada["grupo_rendimento"],
        "score": None if r["score"] is None else round(r["score"], 1),
        "classe_provisoria": prov, "classe_final": final,
        "fit_share": round(r["fit_share"], 0),
        "vetos_macro": "; ".join(v["nome"] for v in r["vetos"] if v["estado"] == "acionado" and v["categoria"] == "macro"),
        "vetos_existenciais": "; ".join(v["nome"] for v in r["vetos"]
                                        if v["estado"] == "acionado" and v["categoria"] == "existencial"),
        "alertas": "; ".join(v["nome"] for v in r["vetos"]
                             if v["alerta"] or (v["estado"] == "acionado" and v["categoria"] == "alerta")),
        "indicadores_automaticos": len(entrada["dados"]),
        **{f"bloco_{b}": (None if blocos.get(b, {}).get("ajustado") is None else round(blocos[b]["ajustado"], 1))
           for b in ["A", "B", "C", "D", "E", "F1", "F2", "G", "H"]},
    }


def _ranking_md(linhas, ano, cfg):
    ok = sorted([l for l in linhas if l["score"] is not None and "dados insuficientes" not in l["classe_final"]],
                key=lambda l: -l["score"])
    fora = [l for l in linhas if l not in ok]
    out = [f"# Ranking automático — ano de referência {ano} (método v{cfg['versao']})", "",
           "Gerado pelo pipeline com os dados das APIs do Banco Mundial e do FMI. **Resultado provisório:**",
           "",
           "- Só entram os indicadores automáticos; os restantes contam como Excluídos e baixam o fit share.",
           "- **Classe** = classe final após a escada de vetos. Conflito armado (UCDP/PRIO) e default soberano "
           "(BoC–BoE) vêm da base de eventos (`python -m pipeline eventos`); correções manuais em `dados/eventos.yaml`.",
           "- O default usa o estado de 2024 (última edição BoC–BoE); com veto existencial e Estado por declarar "
           "mostram-se as duas saídas (funcional / não funcional).",
           "- Perfis, acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.",
           "",
           "| # | País | Score | Classe | Fit share | Vetos | Alertas |",
           "|---|---|---|---|---|---|---|"]
    for i, l in enumerate(ok, 1):
        out.append(f"| {i} | [{l['pais']}](paises/{l['iso3']}.md) | {n(l['score'])} | {l['classe_final']} | "
                   f"{n(l['fit_share'], 0)}% | {'; '.join(x for x in (l['vetos_existenciais'], l['vetos_macro']) if x)} | "
                   f"{l['alertas']} |")
    if fora:
        out += ["", f"## Sem dados suficientes ({len(fora)})", "",
                ", ".join(f"{l['pais']}" for l in sorted(fora, key=lambda l: l["pais"]))]
    contagem = {}
    for l in ok:
        c = l["classe_final"].split(" / ")[-1]           # caso pior quando há duas saídas
        contagem[c] = contagem.get(c, 0) + 1
    out[4:4] = ["**Distribuição:** " + " · ".join(f"{c} {contagem.get(c, 0)}" for c in
                                                 ["Forte", "Moderado", "Intermédio", "Frágil", "Crítico"])
                + " (com duas saídas conta a pior)", ""]
    return "\n".join(out) + "\n"


def carregar_correcoes(raiz: pathlib.Path = RAIZ) -> list[dict]:
    """Correções manuais aos dados das fontes (dados/correcoes.yaml), revistas pelo analista."""
    f = raiz / "dados" / "correcoes.yaml"
    return (yaml.safe_load(f.read_text(encoding="utf-8")) or {}).get("correcoes") or [] if f.exists() else []


def carregar_eventos() -> dict:
    """Eventos automáticos (dados/eventos_auto.yaml) com as declarações manuais (dados/eventos.yaml) por cima."""
    def ler(f):
        return (yaml.safe_load(f.read_text(encoding="utf-8")) or {}) if f.exists() else {}
    from .eventos import juntar_eventos
    return juntar_eventos(ler(RAIZ / "dados" / "eventos_auto.yaml"), ler(RAIZ / "dados" / "eventos.yaml"))


def gerar_eventos(forcar: bool):
    from . import eventos as ev
    paises = baixar_paises(CACHE)
    base = ev.construir(RAIZ, CACHE, paises, baixar_serie, forcar=forcar)
    cab = ("# GERADO AUTOMATICAMENTE por `python -m pipeline eventos` — não editar à mão.\n"
           "# Correções e casos de controlo territorial vão para dados/eventos.yaml, que tem prioridade.\n"
           f"# Cobertura: defaults até {base['cobertura']['defaults_ate']} (BoC–BoE), conflitos até "
           f"{base['cobertura']['conflitos_ate']} (UCDP 26.1), crises bancárias até 2017 (Laeven–Valencia).\n")
    eventos = {"_cobertura": base["cobertura"], **base["eventos"]}    # lido pela validação (fontes desatualizadas)
    (RAIZ / "dados" / "eventos_auto.yaml").write_text(
        cab + yaml.safe_dump(eventos, allow_unicode=True, sort_keys=True, width=200), encoding="utf-8")
    (RAIZ / "resultados").mkdir(exist_ok=True)
    nomes = {p["iso3"]: p["nome"] for p in paises}
    with open(RAIZ / "resultados" / "crises.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["iso3", "pais", "ano", "tipo"])
        for iso, ano, tipo in sorted(base["crises"], key=lambda c: (c[1], c[0], c[2])):
            w.writerow([iso, nomes.get(iso, iso), ano, tipo])
    por_tipo = {}
    for _, _, t in base["crises"]:
        por_tipo[t] = por_tipo.get(t, 0) + 1
    print(f"Eventos: {len(base['eventos'])} países · crises 2000+: {por_tipo}")
    print(f"Sem correspondência (ignorados): {base['sem_correspondencia']}")


def _calcular_ano(ano: int, cfg: dict, apenas: list[str] | None = None, forcar: bool = False):
    """[(meta, entrada, resultado, linha do resumo)] para todos os países, sem escrever nada."""
    fontes, paises, brutos = _carregar(forcar)
    if apenas:
        paises = [p for p in paises if p["iso3"] in apenas]
    isos = {p["iso3"] for p in baixar_paises(CACHE)}
    finais = calcular_finais(fontes, brutos, isos, carregar_correcoes())
    out = []
    for meta, entrada in zip(paises, montar_ano(paises, ano, finais, fontes, carregar_eventos(), cfg)):
        r = analisar(entrada, cfg)
        out.append((meta, entrada, r, _linha_resumo(meta, entrada, r, cfg)))
    return out


def correr(ano: int, config: str, apenas: list[str] | None, forcar: bool):
    cfg = carregar_config(config)
    pasta_dados = RAIZ / "dados" / "auto" / str(ano)
    pasta_res = RAIZ / "resultados" / str(ano)
    (pasta_res / "paises").mkdir(parents=True, exist_ok=True)
    pasta_dados.mkdir(parents=True, exist_ok=True)
    linhas = []
    for meta, entrada, r, linha in _calcular_ano(ano, cfg, apenas, forcar):
        (pasta_dados / f"{meta['iso3']}.yaml").write_text(
            yaml.safe_dump(entrada, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
        (pasta_res / "paises" / f"{meta['iso3']}.md").write_text(gerar_markdown(r, cfg), encoding="utf-8")
        linhas.append(linha)

    guardar_anterior(pasta_res, linhas)
    with open(pasta_res / "resumo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(sorted(linhas, key=lambda l: (l["score"] is None, -(l["score"] or 0))))
    (pasta_res / "ranking.md").write_text(_ranking_md(linhas, ano, cfg), encoding="utf-8")
    print(f"{len(linhas)} países · resultados em {pasta_res}")


def _publicado(caminho: pathlib.Path) -> str | None:
    """Conteúdo do ficheiro na versão publicada (o último commit), ou None fora de um repositório git."""
    import subprocess
    try:
        rel = caminho.resolve().relative_to(RAIZ.resolve()).as_posix()
        r = subprocess.run(["git", "-C", str(RAIZ), "show", f"HEAD:{rel}"], capture_output=True, timeout=30)
    except (ValueError, OSError, subprocess.SubprocessError):
        return None
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def guardar_anterior(pasta_res: pathlib.Path, linhas: list[dict]):
    """Antes de reescrever resumo.csv, guarda a versão publicada em resumo_anterior.csv (para a página «O que mudou»),
    mas só se os resultados mudaram — uma atualização mensal sem novidades não apaga a comparação.

    «Publicada» é a do último commit (o que está no site), não a do disco: uma corrida de teste que não chegou a ser
    publicada não pode passar a ser a referência. Se os resultados voltam a ser os publicados, a comparação
    publicada é reposta."""
    import datetime as dt
    import io
    import re
    atual = pasta_res / "resumo.csv"
    if not atual.exists() or not apenas_paises_todos(pasta_res, linhas):
        return
    novo = io.StringIO()
    w = csv.DictWriter(novo, fieldnames=list(linhas[0]), lineterminator="\r\n")
    w.writeheader()
    w.writerows(sorted(linhas, key=lambda l: (l["score"] is None, -(l["score"] or 0))))
    publicado = _publicado(atual)
    antigo = publicado if publicado is not None else atual.read_text(encoding="utf-8")
    if antigo.replace("\r\n", "\n") == novo.getvalue().replace("\r\n", "\n"):
        for nome in ("resumo_anterior.csv", "resumo_anterior.yaml"):     # desfazer corridas de teste
            if (txt := _publicado(pasta_res / nome)) is not None:
                (pasta_res / nome).write_text(txt, encoding="utf-8")
        return
    rk = pasta_res / "ranking.md"
    texto_rk = _publicado(rk) if publicado is not None else (rk.read_text(encoding="utf-8") if rk.exists() else None)
    versao = m.group(1) if texto_rk and (m := re.search(r"método v([\w.\-]+)\)", texto_rk)) else "?"
    gerado = RAIZ / "site" / "gerado.txt"         # data da última publicação (a data do ficheiro muda com o checkout)
    texto_g = _publicado(gerado) if publicado is not None else (gerado.read_text(encoding="utf-8") if gerado.exists() else None)
    m = re.search(r"gerado em ([\d-]+)", texto_g) if texto_g else None
    data = m.group(1) if m else dt.date.fromtimestamp(atual.stat().st_mtime).isoformat()
    (pasta_res / "resumo_anterior.csv").write_text(antigo, encoding="utf-8")
    (pasta_res / "resumo_anterior.yaml").write_text(yaml.safe_dump({"data": data, "versao": versao}), encoding="utf-8")


def apenas_paises_todos(pasta_res: pathlib.Path, linhas: list[dict]) -> bool:
    """Só se compara uma corrida completa (com --paises fica um resumo parcial que não serve de referência)."""
    with open(pasta_res / "resumo.csv", encoding="utf-8") as f:
        return len(linhas) >= sum(1 for _ in csv.DictReader(f))


def validar(ano: int) -> int:
    from .validar import validar as _validar
    fontes, paises, brutos = _carregar()
    isos = {p["iso3"] for p in paises}
    finais = calcular_finais(fontes, brutos, isos, carregar_correcoes())
    md, novas = _validar(RAIZ, finais, isos, ano, carregar_eventos(), {p["iso3"]: p["nome"] for p in paises})
    destino = RAIZ / "resultados" / str(ano) / "validacao.md"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(md, encoding="utf-8")
    print(f"Validação em {destino}: {novas} anomalia(s) por rever")
    return 1 if novas else 0


def backtest(de: int, ate: int, config: str, horizonte: int, pesos: str | None = None):
    from . import backtest as bt
    cfg = carregar_config(config)
    if pesos:                                            # sensibilidade: outro esquema de pesos das áreas
        from .sensibilidade import aplicar
        cfg = aplicar(cfg, pesos)
    cfg["monte_carlo"]["ativo"] = False                 # só o score central interessa aqui (e é muito mais rápido)
    fontes, paises, brutos = _carregar()
    isos = {p["iso3"] for p in paises}
    finais = calcular_finais(fontes, brutos, isos, carregar_correcoes())
    crises = bt.ler_crises(RAIZ / "resultados" / "crises.csv")
    anos = list(range(de, ate + 1))
    linhas = bt.painel(paises, anos, finais, fontes, carregar_eventos(), cfg, montar_ano, crises, horizonte)
    pasta = RAIZ / "resultados" / "backtest" / f"v{cfg['versao']}"
    pasta.mkdir(parents=True, exist_ok=True)
    with open(pasta / "painel.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    (pasta / "backtest.md").write_text(bt.relatorio(linhas, anos, cfg, horizonte), encoding="utf-8")
    print(f"{len(linhas)} observações · resultados em {pasta}")


def verificar(ano: int, config: str, cache: str | None, hoje: int | None) -> int:
    """Refaz o cálculo de `ano` com os dados brutos da cache e compara nota e classe com o resumo publicado.
    Não escreve nada. Devolve 0 se tudo coincide (diferença de nota < 0,05) e 1 caso contrário."""
    global CACHE, ANO_HOJE
    from .reproducao import comparar
    if cache:
        CACHE = pathlib.Path(cache).resolve()
    ANO_HOJE = hoje
    if not (CACHE / "paises.json").exists():
        print(f"Sem dados brutos em {CACHE}: correr `python -m pipeline baixar` ou usar --cache com um pacote.")
        return 1
    cfg = carregar_config(config)
    novas = [linha for *_, linha in _calcular_ano(ano, cfg)]
    publicado = RAIZ / "resultados" / str(ano) / "resumo.csv"
    with open(publicado, encoding="utf-8") as f:
        antigas = list(csv.DictReader(f))
    txt, ok = comparar(antigas, novas)
    print(txt)
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pipeline")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("baixar")
    b.add_argument("--forcar", action="store_true", help="ignorar a cache e descarregar tudo outra vez")
    c = sub.add_parser("correr")
    c.add_argument("--ano", type=int, required=True)
    c.add_argument("--config", default=str(RAIZ / "config" / CONFIG_PADRAO))
    c.add_argument("--paises", nargs="*")
    c.add_argument("--forcar", action="store_true")
    e = sub.add_parser("eventos", help="construir a base de eventos (defaults, conflitos, crises)")
    e.add_argument("--forcar", action="store_true")
    t = sub.add_parser("backtest", help="o score antecipa as crises dos anos seguintes?")
    t.add_argument("--de", type=int, default=2005)
    t.add_argument("--ate", type=int, default=2021)
    t.add_argument("--horizonte", type=int, default=3)
    t.add_argument("--config", default=str(RAIZ / "config" / CONFIG_PADRAO))
    t.add_argument("--pesos", choices=["iguais", "economico", "social", "institucional"],
                   help="testar outro esquema de pesos das áreas (página «E se os pesos fossem outros?»)")
    k = sub.add_parser("cobertura", help="relatório de cobertura dos dados (depois de `correr`)")
    k.add_argument("--ano", type=int, required=True)
    k.add_argument("--config", default=str(RAIZ / "config" / CONFIG_PADRAO))
    v = sub.add_parser("validar", help="validação automática dos dados (falha se houver anomalias por rever)")
    v.add_argument("--ano", type=int, required=True)
    w = sub.add_parser("site", help="gerar o site estático (pasta site/)")
    w.add_argument("--ano", type=int, help="ano dos resultados (por omissão o mais recente)")
    w.add_argument("--sem-historico", action="store_true", help="não recalcular resultados/historico.csv")
    z = sub.add_parser("pacote", help="pacote de reprodução para revisão externa (.zip em relatorios/)")
    z.add_argument("--ano", type=int, required=True)
    z.add_argument("--destino", help="ficheiro .zip (por omissão relatorios/reproducao-v<versão>-<data>.zip)")
    y = sub.add_parser("verificar", help="refazer o cálculo com a cache e comparar com resultados/<ano>/resumo.csv")
    y.add_argument("--ano", type=int, required=True)
    y.add_argument("--config", default=str(RAIZ / "config" / CONFIG_PADRAO))
    y.add_argument("--cache", help="pasta com os dados brutos (por omissão cache/)")
    y.add_argument("--hoje", type=int, help="ano em que os dados foram descarregados (vem em PACOTE.yaml)")
    a = ap.parse_args(argv)
    if a.cmd == "baixar":
        _carregar(a.forcar)
        print("Séries em cache/")
    elif a.cmd == "cobertura":
        from .cobertura import relatorio
        destino = RAIZ / "resultados" / str(a.ano) / "cobertura.md"
        destino.write_text(relatorio(RAIZ, a.ano, carregar_config(a.config)), encoding="utf-8")
        print(f"Relatório em {destino}")
    elif a.cmd == "site":
        from .site import calcular_historico, gerar
        anos_res = sorted(int(p.name) for p in (RAIZ / "resultados").iterdir() if p.name.isdigit())
        ano = a.ano or anos_res[-1]
        if not a.sem_historico and CACHE.exists():
            cfg_hist = str(RAIZ / "config" / CONFIG_PADRAO)
            print(f"Histórico em {calcular_historico(RAIZ, range(2005, ano + 1), cfg_hist)}")
        print(f"Site em {gerar(RAIZ, ano)}")
    elif a.cmd == "backtest":
        backtest(a.de, a.ate, a.config, a.horizonte, a.pesos)
    elif a.cmd == "validar":
        return validar(a.ano)
    elif a.cmd == "eventos":
        gerar_eventos(a.forcar)
    elif a.cmd == "pacote":
        from .reproducao import pacote
        print(f"Pacote em {pacote(RAIZ, a.ano, carregar_config(RAIZ / 'config' / CONFIG_PADRAO), a.destino)}")
    elif a.cmd == "verificar":
        return verificar(a.ano, a.config, a.cache, a.hoje)
    else:
        correr(a.ano, a.config, a.paises, a.forcar)
    return 0


if __name__ == "__main__":
    sys.exit(main())
