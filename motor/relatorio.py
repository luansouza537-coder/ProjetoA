"""Relatório em Markdown (Passos 3 a 7) e exportação JSON."""
from __future__ import annotations

ESTADO_VETO = {"acionado": "**Sim**", "nao": "Não", "na": "Não aplicável", "nao_verificavel": "Não verificável"}
TIPO = {"observado": "Observado", "metodo": "Derivado (método)", "substituicao": "Derivado (substituição)",
        "projecao": "Projeção", "triangulado": "Triangulado"}


def n(x, d=1, pct=False):
    if x is None:
        return "—"
    if isinstance(x, bool):
        return "Sim" if x else "Não"
    if isinstance(x, (int, float)):
        s = f"{x:,.{d}f}".replace(",", " ").replace(".", ",")
        return s + ("%" if pct else "")
    return str(x)


def barra(score, largura=20):
    if score is None:
        return ""
    k = round(score / 100 * largura)
    return "█" * k + "░" * (largura - k)


def _linha_saida(r, i=0):
    if r["condicional"]:
        cls = "Indeterminada — " + r["motivo_condicional"]
    else:
        c = r["classificacao"][i]
        cls = c["final"] + (f" ({c['etiqueta']})" if c["etiqueta"] else "")
    w = "—" if r["incerteza"] is None else f"±{n(r['incerteza'], 0)}"
    conf = r["confianca"][i] if r["confianca"] else "—"
    return (f"**Método: v{r['versao']} · Classificação: {cls} · Score: {n(r['score'])}/100 · "
            f"Fit share: {n(r['fit_share'], 0)}% · Vetos: {r['n_macro']} macro + {r['n_exist']} existencial · "
            f"Incerteza pela cobertura dos dados (regra do método): {w} · Confiança: {conf}**")


def gerar_markdown(r: dict, cfg: dict) -> str:
    out = []
    p = out.append
    p(f"# {r['pais']} — Análise de país (método v{r['versao']})")
    p(f"Ano de referência: {r['ano_referencia']} · Perfis: {', '.join(r['contexto']['perfis'])} · "
      f"Grupo de dívida: {'FX' if r['contexto']['divida_fx'] else r['contexto']['grupo_divida']}\n")

    if r["vetos_por_declarar"]:
        p("> ⚠️ **Eventos de veto por declarar:** " + "; ".join(r["vetos_por_declarar"]) + ". "
          + ("A classificação fica indeterminada até serem declarados no arquivo de dados (seção `eventos`)."
             if r["vetos_bloqueantes"] else "Declare-os no arquivo de dados (seção `eventos`).") + "\n")
    p("## Saída obrigatória\n")
    if r["classificacao"] and len(r["classificacao"]) == 2:
        p("Estado indeterminado — são reportados os dois resultados (4.9):\n")
        p("- Funcional: " + _linha_saida(r, 0))
        p("- Não funcional: " + _linha_saida(r, 1))
    else:
        p(_linha_saida(r))
    p("")
    if r["condicional"]:
        motivos = []
        if r["fit_share"] < cfg["fit_share"]["limiar_condicional"]:
            motivos.append(f"fit share {n(r['fit_share'], 0)}% < {cfg['fit_share']['limiar_condicional']}%")
        if r["vetos_bloqueantes"]:
            motivos.append("vetos existenciais por declarar: " + ", ".join(r["vetos_bloqueantes"]))
        if not r["cobertura_ok"]:
            motivos.append(f"cobertura mínima falhada (blocos com dados: {', '.join(r['blocos_com_dados']) or 'nenhum'})")
        p(f"Classificação indeterminada ({'; '.join(motivos)}). Cenário central: {n(r['score'])}. "
          f"Cenário pessimista: {n(r['score_min'])}. Cenário optimista: {n(r['score_max'])}.\n")
    else:
        for (a, b), c in zip(r["faixa"], r["classificacao"]):
            p(f"- Classe central: {c['final']}; faixa {a} a {b}" + (f" — {c['teto']}" if c["teto"] else ""))
        p(f"- Limites extremos (todos os dados faltantes no pior e no melhor valor possível): mínimo {n(r['score_min'])} "
          f"· máximo {n(r['score_max'])} (informativos{'; obrigatórios porque o fit share < 50%' if r['fit_share'] < 50 else ''})\n")

    if "monte_carlo" in r:
        mc = r["monte_carlo"]
        p("### Probabilidade por classe (Monte Carlo)\n")
        p(" · ".join(f"{c} {n(v * 100, 0)}%" for c, v in mc["probabilidades"].items() if v > 0))
        p(f"\nScore simulado: P5 {n(mc['p05'])} · P50 {n(mc['p50'])} · P95 {n(mc['p95'])}. {mc['nota']}\n")

    if "coesao" in r:
        co = r["coesao"]
        p("### Índice de Coesão e Legitimidade (não classifica)\n")
        p(f"Score: {n(co['score'])}/100 · Fit share: {n(co['fit_share'], 0)}% · "
          + " · ".join(f"{b} {n(v['ajustado'])}" for b, v in co["blocos"].items()) + "\n")

    if "longo_prazo" in r:
        lp = r["longo_prazo"]
        p("### Sinal de longo prazo (não classifica)\n")
        p(" · ".join(f"{b} {n(v['ajustado'])}" for b, v in lp["blocos"].items()) + "\n")

    p("## Scores por bloco\n")
    p("| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |")
    p("|---|---|---|---|---|---|---|")
    grupos = {**r["central"]["blocos"], **(r.get("coesao", {}).get("blocos", {})),
              **(r.get("longo_prazo", {}).get("blocos", {}))}
    for bl in r["blocos"]:
        if bl.id not in grupos:
            continue
        b = grupos[bl.id]
        parcial = " ⚠ Parcial" if b["cobertura"] < cfg["cobertura_parcial"] else ""
        marca = {"coesao": " (coesão)", "longo_prazo": " (longo prazo)"}.get(bl.grupo, "")
        p(f"| {bl.id} {bl.nome}{marca} | {n(bl.peso)}% | {n(b['bruto'])} | ×{n(r['multiplicadores'][bl.id], 2)} — "
          f"{r['trajetoria'][bl.id]} | {n(b['ajustado'])} | {n(b['cobertura'] * 100, 0)}%{parcial} | `{barra(b['ajustado'])}` |")
    ic = r["contagio"]
    p(f"\nContágio regional: ICR {n(ic['icr'], 2)} — {ic['nota']}"
      + (f"; **−{ic['penalizacao']} pontos**" if ic["penalizacao"] else "") + "\n")

    p("## Tabela de vetos (Passo 5)\n")
    p("| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |")
    p("|---|---|---|---|---|---|---|")
    for v in r["vetos"]:
        p(f"| {v['nome']} | {v['categoria']} | {n(v['valor'])} | {n(v['limiar'])} | {ESTADO_VETO[v['estado']]} | "
          f"{'⚠' if v['alerta'] else ''} | {v['nota']} |")
    if r["estado_funcional"]:
        p(f"\nTeste de funcionalidade do Estado (5.2): **{r['estado_funcional']}**")
    p("")

    p("## Folha de cálculo por bloco (Passo 3)\n")
    for bl in r["blocos"]:
        if bl.id not in grupos:
            continue
        p(f"### {bl.id}. {bl.nome}\n")
        p("| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |")
        p("|---|---|---|---|---|---|---|")
        for l in bl.linhas:
            for f in l.folhas:
                nome = f.nome if len(l.folhas) == 1 else f"{l.nome} › {f.nome}"
                peso = n(l.peso, 0) + "%" if len(l.folhas) == 1 else f"{n(l.peso, 0)}% × {n(f.peso_sub, 0)}%"
                if f.estado == "ok":
                    tipo = TIPO[f.tipo]
                    nota = f.fonte + ("; " + "; ".join(f.avisos) if f.avisos else "")
                else:
                    tipo = "Não aplicável" if f.estado == "na" else "Excluído"
                    nota = f.motivo
                p(f"| {nome} | {n(f.valor, 2)} | {f.ano if f.ano else '—'} | {tipo} | {n(f.score)} | {peso} | {nota} |")
        p("")

    p("## Parecer (Passo 7)\n")
    p("_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; "
      "fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._\n")
    return "\n".join(out)


def para_json(r: dict) -> dict:
    """Versão serializável do resultado (para registro e comparação entre versões)."""
    def folha(f):
        return {k: getattr(f, k) for k in ("id", "nome", "bloco", "linha", "estado", "tipo", "valor", "valor_5a",
                                          "score", "score_5a", "ano", "fonte", "url", "motivo", "avisos", "peso_global")}
    saida = {k: v for k, v in r.items() if k != "blocos"}
    saida["contexto"] = {**r["contexto"], "nao_aplicavel": sorted(r["contexto"]["nao_aplicavel"])}
    saida["indicadores"] = [folha(f) for bl in r["blocos"] for l in bl.linhas for f in l.folhas]
    return saida
