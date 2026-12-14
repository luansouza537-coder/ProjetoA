"""Testes do motor: regras do método v6.7, correções da auditoria e países âncora sintéticos."""
import copy
import pathlib

import pytest
import yaml

from motor import analisar, carregar_config
from motor.escalas import pontuar
from motor.motor import contagio, preparar
from motor.vetos import CLASSES, aplicar_escada

RAIZ = pathlib.Path(__file__).resolve().parent.parent
V66 = carregar_config(RAIZ / "config" / "v6.7.yaml")
V7 = carregar_config(RAIZ / "config" / "v7-rascunho.yaml")
BASE = yaml.safe_load((RAIZ / "dados" / "exemplaria.yaml").read_text(encoding="utf-8"))


def pais(**alteracoes):
    p = copy.deepcopy(BASE)
    dados = alteracoes.pop("dados", {})
    for k, v in dados.items():
        if v is None:
            p["dados"].pop(k, None)
        else:
            p["dados"][k] = {**p["dados"].get(k, {"ano": 2024, "fonte": "teste"}), **v}
    p.update(alteracoes)
    return p


def folha(r, fid):
    return next(f for bl in r["blocos"] for l in bl.linhas for f in l.folhas if f.id == fid)


# ------------------------------------------------------------------ configuração

def test_pesos_dos_blocos_somam_100():
    assert sum(b["peso"] for b in V66["blocos"].values()) == 100


def test_v7_herda_e_altera():
    assert V7["versao"].startswith("7")
    assert "capital_bancario" in V7["blocos"]["B"]["indicadores"]
    assert V7["blocos"]["A"] == V66["blocos"]["A"]


# ------------------------------------------------------------------ escalas (4.1)

def test_banda_menor_e_melhor():
    esc = {"tipo": "banda", "verde": 5, "vermelho": 10}
    assert pontuar(3, esc) == 100
    assert pontuar(5, esc) == 100
    assert pontuar(7.5, esc) == 50
    assert pontuar(10, esc) == 0
    assert pontuar(6.25, esc) == pytest.approx(75)


def test_escala_em_u():
    esc = V66["blocos"]["G"]["indicadores"]["tfr"]["escala"]
    assert pontuar(2.0, esc) == 100
    assert pontuar(1.6, esc) == 50
    assert pontuar(3.0, esc) == 50
    assert pontuar(1.2, esc) == 0
    assert pontuar(4.0, esc) == 0


def test_pib_per_capita_logaritmico_sem_peer_group():
    esc = V66["blocos"]["A"]["indicadores"]["pib_pc_ppp"]["escala"]
    assert pontuar(1000, esc) == 0
    assert pontuar(75000, esc) == 100
    assert 0 < pontuar(10000, esc) < pontuar(40000, esc) < 100


def test_divida_por_grupo():
    esc = V66["blocos"]["C"]["indicadores"]["divida_publica"]["escala"]
    assert pontuar(80, esc, "avancada") == pytest.approx(33.33, abs=0.01)
    assert pontuar(80, esc, "emergente") == 0
    assert pontuar(30, esc, "fx") == pytest.approx(80)


# ------------------------------------------------------------------ fit share (4.6) — correção 1 e 2

def test_dados_completos_tem_fit_share_alto():
    """Derivados por método (juros reais, reservas em meses, Basic Balance) não penalizam."""
    r = analisar(pais(dados={"crescimento_pib": {"tipo": "observado", "ano": 2024}}), V66)
    assert folha(r, "juros_reais").tipo == "metodo"
    assert folha(r, "reservas_meses").tipo == "metodo"
    assert r["fit_share"] > 90


def test_estimar_nunca_e_pior_que_excluir():
    proj = analisar(pais(dados={"vendas_varejo": {"tipo": "projecao"}}), V66)["fit_share"]
    excl = analisar(pais(dados={"vendas_varejo": None}), V66)["fit_share"]
    assert proj > excl


def test_derivado_herda_o_pior_tipo_das_entradas():
    r = analisar(pais(dados={"taxa_politica": {"tipo": "projecao"}}), V66)
    assert folha(r, "juros_reais").tipo == "projecao"


def test_na_sai_do_denominador_sem_penalizar():
    r = analisar(pais(), V66)
    assert folha(r, "ssfssr").estado == "na"
    assert folha(r, "pensoes").estado == "na"


# ------------------------------------------------------------------ dados (Passo 2)

def test_janela_de_idade_por_ciclo():
    r = analisar(pais(dados={"pefa": {"ano": 2019}, "desemprego": {"ano": 2021}}), V66)
    assert folha(r, "pefa").estado == "ok"                      # periódico: 6 anos
    assert any("Antigo" in a for a in folha(r, "pefa").avisos)
    assert folha(r, "desemprego").estado == "excluido"          # macro: 2 anos


def test_coerencia_com_subgrupos():
    r = analisar(pais(dados={"mortalidade_infantil": {"valor": 20, "subgrupos": [11, 13]}}), V66)
    assert folha(r, "mortalidade_infantil").estado == "excluido"


def test_sem_fonte_e_excluido():
    p = pais()
    p["dados"]["fbkf"].pop("fonte")
    assert folha(analisar(p, V66), "fbkf").estado == "excluido"


def test_fallback_neet_e_renormalizacao_da_linha():
    p = pais(dados={"neet": None})
    blocos, _ = preparar(p, V66)
    e = next(b for b in blocos if b.id == "E")
    linha = next(l for l in e.linhas if l.id == "emprego_linha")
    pres = [f for f in linha.folhas if f.estado == "ok"]
    pesos = [f.peso_sub / sum(x.peso_sub for x in pres) for f in pres]
    assert pesos == [0.5, 0.5]


# ------------------------------------------------------------------ perfis

def test_perfil_p1_isenta_indicadores_e_vetos():
    r = analisar(pais(perfis=["P1"], grupo_rendimento="alto"), V66)
    for fid in ("reservas_meses", "emp", "servico_divida"):
        assert folha(r, fid).estado == "na"
    estados = {v["id"]: v["estado"] for v in r["vetos"]}
    assert estados["reservas"] == estados["emp"] == estados["servico_divida"] == "na"
    assert r["contexto"]["grupo_divida"] == "avancada"


# ------------------------------------------------------------------ cobertura (4.3, 4.7) e extremos (4.10)

def test_extremos_envolvem_o_central():
    r = analisar(pais(dados={k: None for k in ("fbkf", "npl", "gini", "wgi_va", "tfr", "receita")}), V66)
    assert r["score_min"] <= r["score"] <= r["score_max"]


def test_condicional_com_dados_insuficientes():
    p = pais()
    p["dados"] = {k: v for k, v in p["dados"].items() if k in ("crescimento_pib", "inflacao_ipc", "receita")}
    r = analisar(p, V66)
    assert r["condicional"] and r["classificacao"] is None
    assert r["score_min"] <= r["score"] <= r["score_max"]


# ------------------------------------------------------------------ vetos (4.9, 5)

@pytest.mark.parametrize("base,macro,exist,estado,esperado", [
    (4, 0, 0, "funcional", ["Forte"]),
    (4, 1, 0, "funcional", ["Moderado"]),
    (1, 1, 0, "funcional", ["Frágil"]),                 # piso Frágil
    (4, 0, 1, "funcional", ["Moderado"]),               # teto Moderado
    (4, 0, 1, "nao_funcional", ["Intermediário"]),
    (2, 0, 1, "nao_funcional", ["Frágil"]),             # piso
    (4, 0, 1, "indeterminado", ["Moderado", "Intermediário"]),
    (4, 1, 1, "funcional", ["Crítico"]),
    (0, 0, 0, "funcional", ["Crítico"]),
])
def test_escada_de_vetos(base, macro, exist, estado, esperado):
    assert [CLASSES[i] for i, _ in aplicar_escada(base, macro, exist, estado)] == esperado


def test_veto_divida_exige_tendencia():
    r = analisar(pais(dados={"divida_publica": {"valor": 80, "valor_5a": None}}), V66)
    v = next(v for v in r["vetos"] if v["id"] == "divida")
    assert v["estado"] == "nao_verificavel"
    r = analisar(pais(dados={"divida_publica": {"valor": 80, "valor_5a": 70}}), V66)
    assert next(v for v in r["vetos"] if v["id"] == "divida")["estado"] == "acionado"


def test_deflacao_sem_recessao_nao_aciona():
    r = analisar(pais(dados={"inflacao_ipc": {"valor": -1.0}}), V66)
    assert next(v for v in r["vetos"] if v["id"] == "inflacao")["estado"] == "nao"


def test_conflito_baixa_intensidade_e_alerta():
    p = pais(eventos={**BASE["eventos"], "conflito": "baixa_intensidade"})
    v = next(v for v in analisar(p, V66)["vetos"] if v["id"] == "conflito")
    assert v["estado"] == "nao" and v["alerta"]


# ------------------------------------------------------------------ contágio (4.5)

def test_icr_nao_aceita_emp_negativo():
    base = {"parceiros": [{"peso": 1, "emp_dp": 0, "rating": "BBB"}] * 3}
    neg = {"parceiros": [{"peso": 1, "emp_dp": -3, "rating": "BBB"}] * 3}
    assert contagio({"contagio": base}, V66)["icr"] == contagio({"contagio": neg}, V66)["icr"]


def test_icr_com_poucos_parceiros_nao_penaliza():
    r = contagio({"contagio": {"parceiros": [{"peso": 1, "emp_dp": 4, "rating": "C"}]}}, V66)
    assert r["icr"] is None and r["penalizacao"] == 0


# ------------------------------------------------------------------ v7

def test_v7_dois_scores():
    r = analisar(pais(), V7)
    assert "F2" not in r["central"]["blocos"] and "H" not in r["central"]["blocos"]
    assert set(r["coesao"]["blocos"]) == {"F2", "H", "EN"}
    assert "monte_carlo" in r
    assert sum(r["monte_carlo"]["probabilidades"].values()) == pytest.approx(1)


def test_v7_teto_por_bloco_critico():
    maus = {"saldo_fiscal": {"valor": -9}, "receita": {"valor": 12}, "juros_receita": {"valor": 30},
            "divida_publica": {"valor": 95}, "protecao_social": {"valor": 2}, "regras_fiscais": {"valor": "sem_regra"}}
    r = analisar(pais(dados=maus), V7)
    assert r["central"]["blocos"]["C"]["ajustado"] < 25
    assert CLASSES.index(r["classificacao"][0]["final"]) <= CLASSES.index("Intermediário")


def test_v7_racionamento_e_veto():
    r = analisar(pais(racionamento_divisas=True), V7)
    assert r["n_macro"] == 1


# ------------------------------------------------------------------ países âncora sintéticos

FORTE = {
    "crescimento_pib": {"valor": 3.5, "tipo": "observado", "ano": 2024}, "fbkf": {"valor": 24}, "producao_industrial": {"valor": 4},
    "emprego_agricultura": {"valor": 3}, "va_manufatura": {"valor": 18}, "pib_pc_ppp": {"valor": 70000},
    "inflacao_ipc": {"valor": 2}, "inflacao_nucleo": {"valor": 2}, "expectativas_inflacao": {"valor": 2},
    "taxa_politica": {"valor": 3}, "saldo_fiscal": {"valor": 1}, "juros_receita": {"valor": 4}, "divida_publica": {"valor": 40},
    "regras_fiscais": {"valor": "regra_com_correcao_e_conselho"}, "protecao_social": {"valor": 15},
    "conta_corrente": {"valor": 4}, "balanca_comercial": {"valor": 3}, "divida_externa": {"valor": 25}, "servico_divida": {"valor": 10},
    "dep_cereais": {"valor": 20}, "dep_energia": {"valor": 10}, "desemprego": {"valor": 3.5}, "informalidade": {"valor": 10},
    "neet": {"valor": 7}, "gini": {"valor": 0.28}, "pobreza_monetaria": {"valor": 0.5}, "idh_d": {"valor": 0.88},
    "oop_saude": {"valor": 12}, "mortalidade_infantil": {"valor": 3, "subgrupos": None}, "lays": {"valor": 11},
    "salario_medio": {"valor": 4500}, "salario_minimo": {"valor": 1800}, "sigi": {"valor": 10}, "spar": {"valor": 90},
    "casamento_infantil": {"valor": 1}, "ituc": {"valor": 1}, "pefa": {"valor": "A"}, "wgi_ge": {"valor": 92},
    "execucao_investimento": {"valor": 92}, "produtividade": {"valor": 2.5}, "wgi_va": {"valor": 90}, "wgi_pv": {"valor": 85},
    "wgi_rq": {"valor": 92}, "wgi_cc": {"valor": 93}, "democracia": {"valor": 95}, "estado_direito": {"valor": 94},
    "rsf": {"valor": 8}, "tfr": {"valor": 1.85}, "dependencia_idosos": {"valor": 12}, "saldo_migratorio": {"valor": 0.5},
    "emigracao_qualificados": {"valor": 3}, "gri": {"valor": 1.2}, "suicidio": {"valor": 9},
}


def test_ancora_forte():
    r = analisar(pais(dados=FORTE, grupo_rendimento="alto"), V66)
    assert r["classificacao"][0]["final"] == "Forte", r["score"]


def test_ancora_critica_com_crise():
    crise = {"inflacao_ipc": {"valor": 45}, "reservas_brutas": {"valor": 8}, "emp": {"valor": 3.1},
             "servico_divida": {"valor": 48}, "divida_publica": {"valor": 105, "valor_5a": 80}}
    p = pais(dados=crise, eventos={**BASE["eventos"], "default": "reestruturacao"})
    r = analisar(p, V66)
    assert r["n_macro"] >= 2
    assert r["classificacao"][0]["final"] == "Crítico"


def test_resultado_reprodutivel():
    a = analisar(pais(), V7)
    b = analisar(pais(), V7)
    assert a["score"] == b["score"] and a["monte_carlo"] == b["monte_carlo"]


# ------------------------------------------------------------------ correções v6.7

def test_trajetoria_exige_tres_variacoes():
    r = analisar(pais(), V66)
    assert r["multiplicadores"]["B"] == 1.0           # só a inflação variava: deixa de decidir sozinha
    assert "variação" in r["trajetoria"]["B"]
    assert r["multiplicadores"]["A"] == 1.05          # A tem variações suficientes


def test_dsa_nao_aplicavel_com_acesso_a_mercado():
    r = analisar(pais(), V66)
    assert folha(r, "dsa").estado == "na"


def test_dsa_conta_sem_acesso_a_mercado():
    r = analisar(pais(acesso_mercado=False), V66)
    assert folha(r, "dsa").estado == "excluido"
    r = analisar(pais(acesso_mercado=False, dados={"dsa": {"valor": "moderado"}}), V66)
    assert folha(r, "dsa").score == 50


def test_evento_existencial_por_declarar_bloqueia():
    p = pais()
    p["eventos"] = {k: v for k, v in p["eventos"].items() if k != "conflito"}
    r = analisar(p, V66)
    assert r["condicional"] and r["classificacao"] is None
    assert "eventos de veto por declarar" in r["motivo_condicional"]
    assert r["vetos_bloqueantes"]


def test_evento_macro_por_declarar_so_avisa():
    p = pais()
    p["eventos"] = {k: v for k, v in p["eventos"].items() if k != "crise_bancaria"}
    r = analisar(p, V7)
    assert not r["condicional"]
    assert any("bancária" in n for n in r["vetos_por_declarar"])


def test_dependencia_de_idosos_como_percentagem_65_mais():
    esc = V66["blocos"]["G"]["indicadores"]["dependencia_idosos"]
    assert "65+" in esc["nome"]
    assert pontuar(10.5, esc["escala"]) == 50


def test_confianca_alinhada_quando_limite_inferior_e_critico():
    from motor.vetos import aplicar_escada
    assert len(aplicar_escada(0, 0, 1, "indeterminado")) == 1
    assert len(aplicar_escada(2, 0, 1, "indeterminado")) == 2


def test_veto_generico_por_indicador():
    from motor.vetos import avaliar_vetos

    class F:                                    # folha mínima
        def __init__(self, v):
            self.valor, self.estado = v, "ok"
    cfg = {"vetos": {"boom": {"nome": "Boom", "categoria": "macro", "indicador": "credit_gap", "limiar": 10}},
           "alerta_proximidade": 0.1, "perfis": {}}
    ctx = {"perfis": [], "divida_fx": False}
    assert avaliar_vetos({}, {"credit_gap": F(12.0)}, cfg, ctx)[0]["estado"] == "acionado"
    assert avaliar_vetos({}, {"credit_gap": F(8.0)}, cfg, ctx)[0]["estado"] == "nao"
    assert avaliar_vetos({}, {}, cfg, ctx)[0]["estado"] == "nao_verificavel"


def test_v68_teto_institucional_e_credito_em_u():
    from motor.escalas import pontuar
    v68 = carregar_config(RAIZ / "config" / "v6.8.yaml")
    esc = v68["blocos"]["B"]["indicadores"]["credito_privado"]["escala"]
    assert pontuar(70, esc) == 100 and pontuar(180, esc) == 0 and 0 < pontuar(140, esc) < 100
    from motor.motor import teto_por_blocos
    res = {"F2": {"ajustado": 14.0, "cobertura": 0.6}}
    idx, nota = teto_por_blocos(res, v68)
    assert CLASSES[idx] == "Moderado" and "instituições" in nota
    assert CLASSES[teto_por_blocos({"F2": {"ajustado": 30.0, "cobertura": 0.6}}, v68)[0]] == "Forte"   # sem teto


def test_v69_liberdades_teto_duplo_e_pesos():
    from motor.motor import teto_por_blocos
    v69 = carregar_config(RAIZ / "config" / "v6.9.yaml")
    assert v69["blocos"]["H"]["peso"] == 12 and "democracia" in v69["blocos"]["H"]["indicadores"]
    assert "democracia" not in v69["blocos"]["F2"]["indicadores"]
    assert sum(b["peso"] for b in v69["blocos"].values()) == 100
    # liberdades quase inexistentes: no máximo Moderado, mesmo com governança perfeita
    idx, nota = teto_por_blocos({"F2": {"ajustado": 100.0, "cobertura": 1.0}, "H": {"ajustado": 5.0, "cobertura": 0.8}}, v69)
    assert CLASSES[idx] == "Moderado" and "liberdades" in nota
    # governança: o limiar desceu para 15 com a escala mais exigente
    assert CLASSES[teto_por_blocos({"F2": {"ajustado": 20.0, "cobertura": 1.0}}, v69)[0]] == "Forte"
    idx, nota = teto_por_blocos({"F2": {"ajustado": 10.0, "cobertura": 1.0}}, v69)
    assert CLASSES[idx] == "Moderado" and "governança" in nota
    # H sem cobertura suficiente não aplica teto
    assert CLASSES[teto_por_blocos({"H": {"ajustado": 5.0, "cobertura": 0.2}}, v69)[0]] == "Forte"


def test_v70_pesos_e_novos_indicadores():
    v70 = carregar_config(RAIZ / "config" / "v7.0.yaml")
    assert v70["versao"] == "7.0" and v70["ignorar_dados"] == ["spar", "dep_cereais", "pobreza_multidim", "pefa"]
    b = v70["blocos"]
    assert set(b["B"]["indicadores"]["endividamento_privado"]["sub"]) == {"credito_privado", "divida_familias"}
    assert "esperanca_vida" in b["E"]["indicadores"]["saude_linha"]["sub"]
    assert "homicidios" in b["F1"]["indicadores"] and "divida_curto_prazo" in b["D"]["indicadores"]


def test_v70_sem_bloco_macro_nao_ha_nota():
    import yaml
    v70 = carregar_config(RAIZ / "config" / "v7.0.yaml")
    assert v70["cobertura_minima"]["pelo_menos_um_macro"] == ["B", "C", "D"]
    assert v70["cobertura_minima"]["blocos"] == 5                       # o resto da regra mantém-se
    cub = RAIZ / "dados" / "auto" / "2025" / "CUB.yaml"
    if cub.exists():
        r = analisar(yaml.safe_load(cub.read_text(encoding="utf-8")), v70)
        assert "sem dados econômicos centrais" in r["motivo_condicional"]


def test_v71_novos_indicadores_e_pesos():
    v71 = carregar_config(RAIZ / "config" / "v7.1.yaml")
    e = v71["blocos"]["E"]["indicadores"]
    assert "subnutricao" in e["saude_linha"]["sub"] and "anos_escolaridade" in e["educacao_linha"]["sub"]
    assert "cpi" in v71["blocos"]["F2"]["indicadores"]["governanca"]["sub"]
    assert v71["blocos"]["D"]["indicadores"]["dep_cereais"]["peso"] == 8
    assert v71["cobertura_minima"]["pelo_menos_um_macro"] == ["B", "C", "D"]      # herdado da v7.0


def _folha(r, fid):
    return next(f for b in r["blocos"] for l in b.linhas for f in l.folhas if f.id == fid)


def test_v72_servico_da_divida_com_nota_minima_em_default():
    v72 = carregar_config(RAIZ / "config" / "v7.2.yaml")
    v72["monte_carlo"]["ativo"] = False
    p = copy.deepcopy(BASE)
    assert _folha(analisar(p, v72), "servico_divida").score > 0
    p["eventos"]["default"] = "default"
    r = analisar(p, v72)
    f = _folha(r, "servico_divida")
    assert f.score == 0 and "default" in f.motivo
    assert f.score_5a in (None, 0)                     # a nota mínima não conta como deterioração na trajetória


def test_v72_grupo_da_uniao_monetaria_e_alerta_bancario_nao_muda_classe():
    v72 = carregar_config(RAIZ / "config" / "v7.2.yaml")
    v72["monte_carlo"]["ativo"] = False
    p = copy.deepcopy(BASE)
    p["grupo_rendimento"], p["acesso_mercado"] = "baixo", False
    p["dados"]["divida_publica"] = {"valor": 62.0, "ano": 2024, "fonte": "x", "valor_5a": 50.0}
    divida = lambda r: next(v for v in r["vetos"] if v["id"] == "divida")
    assert divida(analisar(p, v72))["estado"] == "acionado"                     # fronteira: limiar 55
    p["grupo_divida"] = "uniao_monetaria"
    assert divida(analisar(p, v72))["estado"] == "nao"                          # UEMOA/CEMAC: limiar 70
    sem = analisar(p, v72)
    p["dados"]["credit_gap"] = {"valor": 14.0, "ano": 2024, "fonte": "x"}
    com = analisar(p, v72)
    alerta = next(v for v in com["vetos"] if v["id"] == "risco_bancario")
    assert alerta["estado"] == "acionado" and alerta["categoria"] == "alerta"
    assert com["classificacao"] == sem["classificacao"] and com["n_macro"] == sem["n_macro"]


def test_v74_alerta_credito_rapido_usa_a_subida_em_5_anos():
    import pathlib
    raiz = pathlib.Path(__file__).resolve().parent.parent
    cfg = carregar_config(raiz / "config" / "v7.4.yaml")
    base = {"pais": "X", "iso3": "XXX", "regiao": "", "ano_referencia": 2025, "perfis": ["P4"], "grupo_rendimento": "alto",
            "acesso_mercado": True, "divida_predominante_fx": False, "teste_funcionalidade": {},
            "eventos": {"conflito": "nenhum", "default": "nenhum"}}

    def alerta(valor, v5):
        e = {**base, "dados": {"credito_privado": {"valor": valor, "valor_5a": v5, "tipo": "observado", "ano": 2025,
                                                   "fonte": "BM"}}}
        r = analisar(e, cfg)
        return next(v for v in r["vetos"] if v["id"] == "credito_rapido")
    assert alerta(90.0, 65.0)["estado"] == "acionado"       # +25 p.p.
    assert alerta(90.0, 80.0)["estado"] == "nao"            # +10 p.p.
    assert alerta(90.0, None)["estado"] == "nao_verificavel"
    r = analisar({**base, "dados": {"credito_privado": {"valor": 90.0, "valor_5a": 60.0, "tipo": "observado",
                                                         "ano": 2025, "fonte": "BM"}}}, cfg)
    assert r["n_macro"] == 0                                 # alerta: não conta como veto


def test_v75_poucos_dados_nao_dao_vantagem():
    """Uma área com menos de metade dos dados é puxada para 50 (só para baixo) e sem 65% de dados não há Forte."""
    import pathlib
    from motor.motor import agregar, classificar, preparar
    raiz = pathlib.Path(__file__).resolve().parent.parent
    cfg = carregar_config(raiz / "config" / "v7.5.yaml")
    assert classificar(90.0, {}, 0, 0, "funcional", cfg, 60.0)[0]["final"] == "Moderado"
    assert classificar(90.0, {}, 0, 0, "funcional", cfg, 70.0)[0]["final"] == "Forte"
    base = {"pais": "X", "iso3": "XXX", "regiao": "", "ano_referencia": 2025, "perfis": ["P4"], "grupo_rendimento": "alto",
            "acesso_mercado": True, "divida_predominante_fx": False, "teste_funcionalidade": {},
            "eventos": {"conflito": "nenhum", "default": "nenhum"}}

    def bloco_b(inflacao):
        e = {**base, "dados": {"inflacao_ipc": {"valor": inflacao, "tipo": "observado", "ano": 2025, "fonte": "FMI"}}}
        return analisar(e, cfg)["central"]["blocos"]["B"]
    bom, mau = bloco_b(2.0), bloco_b(60.0)
    assert bom["cobertura"] < 0.5 and 50 < bom["ajustado"] < 100     # puxado para baixo
    assert mau["ajustado"] < 10                                       # área má: não é puxada para cima
