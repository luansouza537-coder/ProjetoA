"""Site estático “Raio-X dos Países” (pasta site/, publicada pela Vercel).

    python -m pipeline site            # usa o ano mais recente em resultados/

Lê resultados/<ano>/, resultados/historico.csv, resultados/backtest/, dados/auto/<ano>/ e docs/.
Escreve HTML simples, sem dependências externas além de uma fonte do Google Fonts.
"""
from __future__ import annotations

import csv
import datetime as dt
import functools
import html
import json
import math
import pathlib
import re
import shutil
import statistics

import yaml

from motor import analisar, carregar_config

from .markdown_html import md_para_html

NOME_SITE = "Raio-X dos Países"
URL_SITE = "https://projeto-a-gules.vercel.app"
FIT_SHARE_BOM = 65      # abaixo disto: “dados limitados” (v7.5: a classe não passa de Moderado)
CLASSES = ["Forte", "Moderado", "Intermediário", "Frágil", "Crítico"]
CLASSE_TXT = {
    "Forte": "Economia equilibrada, contas em ordem, boas condições de vida e instituições sólidas.",
    "Moderado": "Base sólida no geral, com alguns pontos fracos a acompanhar.",
    "Intermediário": "Pontos fortes e fracos em equilíbrio; mais exposto quando as coisas correm mal.",
    "Frágil": "Desequilíbrios importantes em várias áreas ao mesmo tempo.",
    "Crítico": "Problemas graves — guerra, dívida em default, inflação descontrolada — ou várias áreas muito fracas.",
}
# área: (nome simples, ícone (não usado desde o redesenho), o que mede)
AREAS = {
    "A": ("Economia e produção", "", "Crescimento, renda por pessoa, investimento e indústria."),
    "B": ("Preços, moeda e bancos", "", "Inflação, taxa de câmbio, juros e saúde do crédito."),
    "C": ("Contas do Estado", "", "Saldo do orçamento, receita, dívida pública e quanto se paga de juros."),
    "D": ("Relações com o exterior", "", "Comércio, reservas em moeda estrangeira e dívida ao exterior."),
    "E": ("Trabalho e condições de vida", "", "Emprego e informalidade, desigualdade, pobreza, fome, expectativa de vida, saúde, educação e igualdade de gênero."),
    "F1": ("Capacidade do Estado", "", "Eficácia do governo, segurança, refugiados e acesso a água, saneamento, eletricidade e internet."),
    "F2": ("Governança e justiça", "", "Estabilidade política, qualidade das regras, corrupção e Estado de direito."),
    "G": ("População", "", "Filhos por mulher, envelhecimento e migração."),
    "H": ("Liberdades e direitos", "", "Democracia, direitos políticos e civis, liberdade de expressão e de imprensa, poder político das mulheres."),
}
REGIME_TXT = {0: "autocracia fechada", 1: "autocracia eleitoral", 2: "democracia eleitoral", 3: "democracia liberal"}
REGIOES = {
    "East Asia & Pacific": "Ásia Oriental e Pacífico",
    "Europe & Central Asia": "Europa e Ásia Central",
    "Latin America & Caribbean": "América Latina e Caribe",
    "Middle East, North Africa, Afghanistan & Pakistan": "Oriente Médio e Norte da África",
    "North America": "América do Norte",
    "South Asia": "Ásia do Sul",
    "Sub-Saharan Africa": "África Subsaariana",
}
RENDIMENTO = {"alto": "Alta", "medio_alto": "Média-alta", "medio_baixo": "Média-baixa", "baixo": "Baixa"}
# indicador: (nome simples, formato do valor, casas decimais)
INDIC = {
    "crescimento_pib": ("Crescimento da economia", "{v}% ao ano", 1),
    "pib_pc_ppp": ("Renda média por pessoa", "{v} dólares por ano, ajustados ao custo de vida", 0),
    "fbkf": ("Investimento", "{v}% do PIB", 1),
    "producao_industrial": ("Crescimento da indústria", "{v}% ao ano", 1),
    "emprego_agricultura": ("Emprego na agricultura", "{v}% dos empregos", 1),
    "va_manufatura": ("Peso da indústria transformadora", "{v}% do PIB", 1),
    "inflacao_ipc": ("Inflação", "{v}% ao ano", 1),
    "reer_desvio": ("Moeda cara ou barata face ao habitual", "{v}% de diferença face à média de 10 anos", 1),
    "juros_reais": ("Juros, descontada a inflação", "{v}% ao ano", 1),
    "credito_privado": ("Crédito a famílias e empresas", "{v}% do PIB", 0),
    "credit_gap": ("Crédito acima do ritmo habitual", "{v} pontos do PIB", 1),
    "npl": ("Crédito malparado", "{v}% dos empréstimos", 1),
    "saldo_fiscal": ("Saldo do orçamento antes de juros", "{v}% do PIB", 1),
    "receita": ("Receita do Estado", "{v}% do PIB", 1),
    "juros_receita": ("Juros da dívida pública", "{v}% da receita", 1),
    "divida_publica": ("Dívida pública", "{v}% do PIB", 0),
    "balanca_comercial": ("Exportações menos importações", "{v}% do PIB", 1),
    "conta_corrente": ("Saldo com o exterior", "{v}% do PIB", 1),
    "reservas_meses": ("Reservas em moeda estrangeira", "{v} meses de importações", 1),
    "divida_externa": ("Dívida externa", "{v}% da renda nacional", 0),
    "servico_divida": ("Pagamento da dívida externa", "{v}% das exportações", 1),
    "remessas": ("Dinheiro enviado por emigrantes", "{v}% do PIB", 1),
    "basic_balance": ("Saldo com o exterior, contando o investimento estrangeiro", "{v}% do PIB", 1),
    "ied_liquido": ("Investimento estrangeiro líquido", "{v}% do PIB", 1),
    "dep_energia": ("Energia importada", "{v}% do consumo", 0),
    "desemprego": ("Desemprego", "{v}%", 1),
    "neet": ("Jovens sem estudar nem trabalhar", "{v}%", 1),
    "informalidade": ("Emprego precário (por conta própria ou familiar)", "{v}% dos empregos", 0),
    "gini": ("Desigualdade de renda", "{v} (0 = todos iguais; 1 = um tem tudo)", 2),
    "pobreza_monetaria": ("Pobreza extrema", "{v}% da população", 1),
    "pobreza_multidim": ("Pobreza multidimensional (falta de saúde, educação e condições de vida)", "{v}% da população", 1),
    "mortalidade_infantil": ("Mortalidade infantil", "{v} por mil nascimentos", 1),
    "oop_saude": ("Saúde paga do próprio bolso", "{v}% da despesa em saúde", 0),
    "matricula_superior": ("Acesso ao ensino superior", "{v}% (taxa bruta)", 0),
    "lays": ("Anos de escola com aprendizagem efetiva", "{v} anos", 1),
    "suicidio": ("Taxa de suicídio", "{v} por 100 mil", 1),
    "casamento_infantil": ("Casamento antes dos 18 anos", "{v}% das mulheres", 0),
    "wgi_ge": ("Eficácia do governo", "melhor do que {v}% dos países", 0),
    "vacinacao": ("Crianças vacinadas contra o sarampo", "{v}%", 0),
    "medicos": ("Médicos", "{v} por 1.000 habitantes", 1),
    "conclusao_primario": ("Crianças que concluem os anos iniciais do ensino fundamental", "{v}%", 0),
    "cozinha_limpa": ("Casas que cozinham com gás ou eletricidade", "{v}%", 0),
    "pefa": ("Qualidade das estatísticas oficiais (Banco Mundial)", "{v} em 100", 0),
    "agua": ("Acesso a água potável", "{v}% da população", 0),
    "saneamento": ("Acesso a saneamento", "{v}% da população", 0),
    "eletricidade": ("Acesso a eletricidade", "{v}% da população", 0),
    "movel": ("Celulares", "{v} por 100 habitantes", 0),
    "internet": ("Usuários de internet", "{v}% da população", 0),
    "produtividade": ("Crescimento da produtividade", "{v}% ao ano", 1),
    "wgi_va": ("Voz dos cidadãos e eleições (Banco Mundial)", "melhor do que {v}% dos países", 0),
    "wgi_pv": ("Estabilidade política", "melhor do que {v}% dos países", 0),
    "wgi_rq": ("Qualidade das regras para empresas", "melhor do que {v}% dos países", 0),
    "wgi_cc": ("Controle da corrupção", "melhor do que {v}% dos países", 0),
    "estado_direito": ("Estado de direito", "melhor do que {v}% dos países", 0),
    "democracia": ("Democracia (V-Dem, 0 a 100)", "{v}", 0),
    "direitos_fh": ("Direitos políticos e liberdades civis (Freedom House, 0 a 100)", "{v}", 0),
    "expressao": ("Liberdade de expressão (V-Dem, 0 a 100)", "{v}", 0),
    "rsf": ("Liberdade de imprensa (RSF; 0 = mais livre)", "{v}", 0),
    "imprensa": ("Liberdade de imprensa (V-Dem; 100 = mais livre)", "{v}", 0),
    "mulheres_poder": ("Poder político das mulheres (V-Dem, 0 a 100)", "{v}", 0),
    "combustiveis_exportacoes": ("Peso do petróleo e gás nas exportações", "{v}% das exportações de bens", 0),
    "participacao_feminina": ("Mulheres no mercado de trabalho", "{v} por cada 100 homens", 0),
    "emp": ("Pressão sobre a moeda", "{v} (acima de 2 é pressão forte)", 1),
    "divida_familias": ("Dívida das famílias", "{v}% do PIB", 0),
    "divida_curto_prazo": ("Dívida externa a pagar num ano", "{v}% das reservas", 0),
    "protecao_social": ("Pessoas com alguma proteção social", "{v}% da população", 0),
    "idh_d": ("Desenvolvimento humano ajustado à desigualdade (0 a 1)", "{v}", 2),
    "ituc": ("Respeito pelos direitos laborais (OIT; 0 = pleno)", "{v} em 10", 1),
    "esperanca_vida": ("Expectativa de vida", "{v} anos", 1),
    "homicidios": ("Homicídios", "{v} por 100 mil habitantes", 1),
    "refugiados": ("Refugiados que fugiram do país", "{v}% da população", 1),
    "mulheres_lei": ("Igualdade de mulheres e homens na lei (Banco Mundial)", "{v} em 100", 0),
    "informalidade_oit": ("Emprego informal (sem contrato nem proteção social)", "{v}% dos empregos", 0),
    "anos_escolaridade": ("Anos de escola esperados para uma criança", "{v} anos", 1),
    "spar": ("Preparação para epidemias (OMS, 0 a 100)", "{v}", 0),
    "cpi": ("Percepção da corrupção (TI; 100 = muito limpo)", "{v}", 0),
    "subnutricao": ("Pessoas subnutridas", "{v}% da população", 1),
    "dep_cereais": ("Cereais importados", "{v}% do consumo", 0),
    "tfr": ("Filhos por mulher", "{v}", 1),
    "dependencia_idosos": ("População com 65 ou mais anos", "{v}% do total", 1),
    "saldo_migratorio": ("Saldo migratório", "{v}% da população por ano", 2),
}
# Frase simples por indicador técnico, conforme a leitura (bom / medio / fraco). Função (valor, leitura) -> texto.
LEIGO = {
    "emp": {"bom": "a moeda está estável", "medio": "a moeda está sob alguma pressão",
            "fraco": "a moeda está caindo e as reservas a esvaziar mais do que o normal"},
    "reer_desvio": {"bom": "a moeda está perto do seu valor habitual", "medio": "a moeda se afastou do valor habitual",
                    "fraco": "a moeda está muito afastada do valor habitual: risco de correção brusca"},
    "juros_reais": lambda v, n: ("juros equilibrados: poupar compensa e o crédito não é caro demais" if n == "bom" else
                                 "juros acima da inflação, mas altos: o crédito fica caro" if v > 4 else
                                 "juros abaixo da inflação: quem poupa perde dinheiro"),
    "npl": {"bom": "poucos empréstimos por pagar", "medio": "parte dos empréstimos não está sendo paga",
            "fraco": "muitos empréstimos não estão sendo pagos: os bancos ficam frágeis"},
    "saldo_fiscal": lambda v, n: ("o Estado cobre as despesas com o que cobra, sem contar os juros" if v >= 0 else
                                  "sem contar os juros, o orçamento está quase equilibrado" if v > -1 else
                                  "o Estado gasta mais do que cobra, mesmo sem contar os juros"),
    "juros_receita": lambda v, n: f"de cada 100 cobrados pelo Estado, {_n(v, 0)} vão para juros da dívida",
    "servico_divida": lambda v, n: f"de cada 100 ganhos com exportações, {_n(v, 0)} vão para pagar dívida externa",
    "reservas_meses": lambda v, n: f"as reservas pagariam {_n(v, 0) if v >= 2 else _n(v, 1)} meses de importações se as exportações parassem",
    "conta_corrente": lambda v, n: ("o país recebe do exterior mais do que gasta" if v >= 0 else
                                    "o país gasta no exterior um pouco mais do que recebe" if n != "fraco" else
                                    "o país gasta no exterior muito mais do que recebe e precisa de financiamento"),
    "basic_balance": lambda v, n: ("as entradas de dinheiro do exterior cobrem as saídas" if v >= 0 else
                                   "as saídas de dinheiro para o exterior superam as entradas"),
    "divida_curto_prazo": lambda v, n: f"a dívida externa a pagar este ano equivale a {_n(v, 0)}% das reservas",
    "fbkf": {"bom": "o investimento é suficiente para crescer", "medio": "o investimento é pouco para crescer rápido",
             "fraco": "o investimento é muito baixo: o crescimento futuro fica limitado"},
    "gini": {"bom": "desigualdade baixa", "medio": "desigualdade média", "fraco": "desigualdade alta"},
    "credito_privado": lambda v, n: ("crédito em nível saudável" if n == "bom" else
                                     "pouco crédito: famílias e empresas têm dificuldade em pedir emprestado" if v < 60 else
                                     "muito crédito: risco de endividamento excessivo"),
    "dependencia_idosos": {"bom": "população jovem", "medio": "a população está envelhecendo",
                           "fraco": "população envelhecida: mais pressão sobre pensões e saúde"},
    "tfr": lambda v, n: ("natalidade equilibrada" if n == "bom" else
                         "poucos filhos: a população vai envelhecer e diminuir" if v < 2 else
                         "muitos filhos: a população cresce rápido"),
    "saldo_migratorio": lambda v, n: ("entra mais gente do que sai" if v > 0 else "sai mais gente do que entra"),
    "rsf": {"bom": "imprensa livre", "medio": "imprensa com limitações", "fraco": "imprensa sob forte pressão"},
    "imprensa": {"bom": "imprensa livre", "medio": "imprensa com limitações", "fraco": "imprensa sob forte pressão"},
    "ituc": {"bom": "direitos laborais respeitados", "medio": "violações dos direitos laborais",
             "fraco": "os direitos laborais não são garantidos"},
    "idh_d": {"bom": "bom desenvolvimento, bem repartido", "medio": "desenvolvimento médio ou mal repartido",
              "fraco": "desenvolvimento baixo"},
    "pefa": {"bom": "estatísticas oficiais confiáveis", "medio": "estatísticas oficiais com falhas",
             "fraco": "estatísticas oficiais pouco confiáveis: os outros números merecem cautela"},
}


def frase_leigo(fid: str, valor, nivel: str) -> str:
    f = LEIGO.get(fid)
    if f is None or not isinstance(valor, (int, float)):
        return ""
    return f(valor, nivel) if callable(f) else f.get(nivel, "")


VETO_TXT = {
    "divida": "A dívida pública está acima do nível preocupante para este tipo de país e continua subindo.",
    "inflacao": "A inflação está muito alta (acima de 25% ao ano).",
    "reservas": "As reservas em moeda estrangeira cobrem menos de 2 meses de importações.",
    "emp": "A moeda está sob forte pressão.",
    "servico_divida": "O pagamento da dívida externa consome mais de 40% das exportações.",
    "conflito": "O país está em guerra (mais de 1000 mortes por ano em combates).",
    "default": "O país está em default da dívida (default).",
}
ALERTA_TXT = {
    "divida": "A dívida pública está perto do nível preocupante, ou acima dele mas sem estar subindo.",
    "inflacao": "A inflação está perto do limite de alerta.",
    "reservas": "As reservas em moeda estrangeira estão perto do mínimo recomendado.",
    "servico_divida": "O pagamento da dívida externa está perto do limite de alerta.",
    "conflito": "Há conflito armado de baixa intensidade no país.",
    "default": "A análise de dívida do FMI aponta risco alto.",
    "risco_bancario": "O crédito cresceu muito acima da tendência: risco de crise bancária nos próximos anos.",
    "credito_rapido": "O crédito à economia subiu mais de 20 pontos do PIB em 5 anos: risco de crise bancária nos próximos anos.",
}
def alerta_txt(v: dict) -> str:
    """Texto de um aviso “a acompanhar” (alerta grave perto do limite, ou acima dele sem a condição completa),
    com os valores do país."""
    val, lim = v.get("valor"), v.get("limiar")
    num = isinstance(val, (int, float)) and isinstance(lim, (int, float))
    if v["id"] == "divida" and num:
        if val > lim:
            m = re.search(r"variação 5 anos ([+-]?[\d.]+)", v.get("nota") or "")
            if "não verificável" in (v.get("nota") or "") or not m:
                return (f"A dívida pública ({_n(val, 0)}% do PIB) está acima do nível preocupante para este tipo de país "
                        f"({_n(lim, 0)}%), mas não há dados para ver se está subindo — por isso ainda não é um alerta grave.")
            var = float(m.group(1))
            mov = (f"desceu {_n(abs(var), 1)} pontos do PIB" if var < 0 else f"subiu só {_n(var, 1)} pontos do PIB")
            return (f"A dívida pública ({_n(val, 0)}% do PIB) está acima do nível preocupante para este tipo de país "
                    f"({_n(lim, 0)}%), mas em 5 anos {mov} — por isso não é um alerta grave. O alerta exige as duas "
                    "coisas: dívida alta e subindo 3 pontos ou mais. Uma dívida alta mas estável preocupa menos: "
                    "mostra que o país a consegue pagar sem pedir cada vez mais.")
        casas = 1 if lim - val < 1 else 0          # 89,7 contra 90: não escrever “90% perto de 90%”
        return (f"A dívida pública ({_n(val, casas)}% do PIB) está perto do nível preocupante para este tipo de país "
                f"({_n(lim, 0)}%).")
    if v["id"] == "inflacao" and num:
        return f"A inflação ({_n(val, 1)}%) está perto do limite de alerta grave ({_n(lim, 0)}%)."
    if v["id"] == "reservas" and num:
        return (f"As reservas em moeda estrangeira ({_n(val, 1)} meses de importações) estão perto do mínimo de alerta "
                f"({_n(lim, 0)} meses).")
    if v["id"] == "servico_divida" and num:
        return (f"O pagamento da dívida externa ({_n(val, 0)}% das exportações) está perto do limite de alerta grave "
                f"({_n(lim, 0)}%).")
    return ALERTA_TXT.get(v["id"], v["nome"] + " (perto do limite)")


FAQ = [
    ("De onde vêm os dados?",
     "De fontes públicas e gratuitas: Banco Mundial, Fundo Monetário Internacional, Organização Mundial da Saúde, "
     "UNESCO, Organização Internacional do Trabalho, Universidade de Uppsala (conflitos armados), Bank of Canada / "
     "Bank of England (calotes de dívida) e, via Our World in Data, V-Dem, Freedom House, Repórteres Sem "
     "Fronteiras, Transparência Internacional e PNUD. O site é recalculado quando os dados são atualizados, com o que cada fonte "
     "publicou; a maioria das fontes atualiza os seus dados uma vez por ano."),
    ("A nota é uma previsão?",
     "Não. É um retrato do estado do país hoje, área por área. Testamos o método nos anos de 2005 a 2021: os países "
     "com nota baixa tiveram muito mais crises de dívida e de moeda nos três anos seguintes."),
    ("Porque é que um país não tem nota?",
     "Para dar uma nota exigimos dados suficientes em pelo menos 5 áreas, e pelo menos uma tem que ser econômica "
     "(preços e moeda, contas do Estado ou relações com o exterior). Alguns microestados, territórios e países "
     "fechados (como a Coreia do Norte ou Cuba) não publicam dados suficientes."),
    ("Posso usar isto para investir?",
     "Serve para perceber e comparar países, não é aconselhamento de investimento. Os resultados são automáticos "
     "e alguns indicadores do método ainda não estão incluídos."),
    ("Porque é que a Tchéquia ou a Lituânia aparecem à frente da Noruega ou da Suíça?",
     "Porque a nota mede solidez, não riqueza. Um país de renda média-alta com inflação baixa, contas do Estado "
     "e com o exterior equilibradas e instituições sólidas pode ficar à frente de um país mais rico que, nesse ano, "
     "cresceu pouco ou depende de um só produto. A ficha de cada país mostra área por área onde ganha e onde perde. E no "
     "topo as diferenças são pequenas: a nota de um país muda em média cerca de 3 pontos de um ano para o outro, por isso "
     "quatro ou cinco lugares no topo valem pouco."),
    ("Porque é que um país rico pode não ser “Forte”?",
     "Porque a nota não mede só dinheiro. Um país muito rico pode ter contas públicas e reservas excelentes e, mesmo "
     "assim, não ter eleições livres, imprensa livre ou direitos políticos. Esses países ficam no máximo em "
     "Moderado: o retrato fica incompleto sem as liberdades, e a riqueza que depende de um só produto (como o "
     "petróleo) também é um risco. O mesmo limite vale para países com dados para menos de 65% do que o método "
     "avalia (muitos microestados): sem ver as áreas que faltam, não se pode concluir que são sólidos."),
    ("De quando são os dados?",
     "Usamos o dado mais recente de cada indicador, desde que não seja antigo demais (2 anos para os dados "
     "econômicos, 3 a 6 para os índices e pesquisas; os mais antigos ficam de fora). Na ficha de cada país, em "
     "“Ver detalhes técnicos”, está o ano e a fonte de cada número. Os dados são atualizados de tempos em tempos com o que as "
     "fontes publicaram nesse meio-tempo, mas a maioria publica uma vez por ano: uma atualização muitas vezes não muda "
     "nada, e a data no fim de cada página é a do último cálculo, não a dos dados."),
]


def _n(x, d=1) -> str:
    if x is None or x == "":
        return "—"
    s = f"{float(x):,.{d}f}"
    return s.replace(",", " ").replace(".", ",")


from pipeline import CORTES_CLASSE, arredondar_nota  # noqa: E402


def _nota(x) -> str:
    """Nota sem casas decimais, exceto quando o arredondamento a levaria a um limite de classe que ela não atinge
    (ex.: 54,6 é Intermediário; mostrar “55” contradizia a regra “Moderado a partir de 55”)."""
    if x is None or x == "":
        return "—"
    v = float(x)
    if any(c - 0.5 <= v < c for c in CORTES_CLASSE):
        return _n(math.floor(v * 10) / 10, 1)
    return _n(v, 0)


def _f(x):
    return None if x in (None, "") else float(x)


def leitura(score) -> tuple[str, str]:
    if score is None:
        return "Sem dados", "na"
    if score >= 70:
        return "Bom", "bom"
    if score >= 40:
        return "Médio", "medio"
    return "Fraco", "fraco"


def classe_base(c: str) -> str | None:
    partes = [p for p in c.split(" / ") if p in CLASSES]
    return partes[-1] if partes else None


def selo(classe: str, grande=False) -> str:
    partes = [p for p in classe.split(" / ") if p in CLASSES]
    if not partes:
        return '<span class="selo selo-na">Sem nota</span>'
    g = " selo-g" if grande else ""
    return " ou ".join(f'<span class="selo selo-{CLASSES.index(p)}{g}">{p}</span>' for p in partes)


def barra(score, cls="") -> str:
    if score is None:
        return '<span class="barra vazia" aria-hidden="true"></span>'
    return f'<span class="barra {cls}" aria-hidden="true"><i style="width:{max(0, min(100, score)):.0f}%"></i></span>'


def area_min(b: str) -> str:
    """Nome da área em minúsculas para o meio de uma frase (mantém “Estado”)."""
    return AREAS[b][0][0].lower() + AREAS[b][0][1:]


def _lista_pt(xs: list[str]) -> str:
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " e " + xs[-1]


# ---------------------------------------------------------------- moldura

def pagina(titulo: str, corpo: str, raiz: str = "", ativo: str = "", descricao: str = "") -> str:
    def nav(href, nome, chave):
        cur = ' aria-current="page"' if chave == ativo else ""
        return f'<a href="{raiz}{href}"{cur}>{nome}</a>'
    desc = descricao or ("Um retrato de cada país em dados: economia, contas públicas, sociedade, instituições e "
                         "população, explicados em linguagem simples.")
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NOME_SITE}">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0d0d0d">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{raiz}estilo.css">
</head>
<body>
<header class="topo"><div class="faixa topo-in">
<a class="marca" href="{raiz}index.html">{NOME_SITE}</a>
<nav aria-label="Principal">{nav("index.html", "Início", "inicio")}{nav("explorar.html", "Explorar", "explorar")}{nav("comparar.html", "Comparar", "comparar")}{nav("metodo.html", "Como funciona", "metodo")}{nav("mudou.html", "O que mudou", "mudou")}</nav>
</div></header>
<main>
{corpo}
</main>
<footer class="rodape"><div class="faixa">
<p class="versao-site">Método v{VERSAO_SITE[0]} · ano avaliado {VERSAO_SITE[1]} · calculado em {ATUALIZADO[0]}</p>
<p><strong>{NOME_SITE}</strong> — um retrato de cada país com dados públicos. Resultados automáticos e provisórios;
não é aconselhamento de investimento. A maioria dos dados é anual e sai com atraso: cada ficha diz o ano de cada
número.</p>
<p><a href="{raiz}metodo.html">Como funciona</a> · <a href="{raiz}validacao.html">O método é confiável?</a> ·
<a href="{raiz}mudou.html">O que mudou</a> · <a href="{raiz}explorar.html#descargas">Baixar os dados</a> ·
Dados: Banco Mundial, FMI, OMS, OIT, UCDP (Uppsala), Bank of Canada / Bank of England e Our World in Data.
Mapa-múndi: Natural Earth (domínio público). Mapas das fichas: © colaboradores do OpenStreetMap. Bandeiras:
flag-icons (licença MIT).</p>
</div></footer>
<script src="{raiz}app.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- dados

def carregar(raiz: pathlib.Path, ano: int):
    pasta = raiz / "resultados" / str(ano)
    with open(raiz / "dados" / "nomes_pt.csv", encoding="utf-8") as f:
        nomes = {r["iso3"]: r["nome"] for r in csv.DictReader(f)}
    with open(pasta / "resumo.csv", encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    for l in linhas:
        l["nome_pt"] = nomes.get(l["iso3"], l["pais"])
        l["regiao_pt"] = REGIOES.get(l["regiao"], l["regiao"])
        l["rend_pt"] = RENDIMENTO.get(l["rendimento"], l["rendimento"])
        l["classificado"] = bool(l["score"]) and "insuficientes" not in l["classe_final"]
        l["base"] = classe_base(l["classe_final"]) if l["classificado"] else None
        l["dados_limitados"] = l["classificado"] and float(l["fit_share"] or 0) < FIT_SHARE_BOM
    ok = sorted([l for l in linhas if l["classificado"]], key=lambda l: -float(l["score"]))
    for pos, l in enumerate(ok, 1):
        l["pos"] = pos
    hist = {}
    HIST_AREAS.clear()
    HIST_VETOS.clear()
    hp = raiz / "resultados" / "historico.csv"
    if hp.exists():
        with open(hp, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                hist.setdefault(r["iso3"], []).append((int(r["ano"]), _f(r["score"]), r["classe"]))
                HIST_VETOS.setdefault(r["iso3"], {})[int(r["ano"])] = [v for v in (r.get("vetos") or "").split("; ") if v]
                for b in AREAS:
                    if r.get(f"bloco_{b}"):
                        HIST_AREAS.setdefault(r["iso3"], {}).setdefault(b, []).append((int(r["ano"]), float(r[f"bloco_{b}"])))
    return linhas, ok, hist


HIST_AREAS: dict[str, dict[str, list]] = {}      # {iso: {área: [(ano, nota)]}}, preenchido por carregar()
HIST_VETOS: dict[str, dict[int, list[str]]] = {}  # {iso: {ano: [alertas graves (nome técnico)]}}, preenchido por carregar()
COBERTURA_MAX = [85]                              # cobertura máxima possível (%), calculada por gerar()
ROT_VETOS: dict[str, str] = {}                    # nome técnico do alerta grave → texto curto, preenchido por gerar()


def classe_da_nota(s: float) -> str:
    """A classe que a nota daria sozinha, sem alertas graves nem limites."""
    for lim, nome in ((75, "Forte"), (55, "Moderado"), (40, "Intermediário"), (25, "Frágil")):
        if s >= lim:
            return nome
    return "Crítico"


def porque_classe(classe: str, nota: float, vetos: list[str]) -> str:
    """Frase curta quando a classe não é a que a nota daria (alertas graves ou limites de classe)."""
    base = classe_da_nota(nota)
    if classe_base(classe) in (None, base):
        return ""
    if vetos:
        txt = _lista_pt([ROT_VETOS.get(v, v) for v in vetos])
        return (f"pela nota seria {base}; {'alerta grave' if len(vetos) == 1 else 'alertas graves'}: {txt}")
    return f"pela nota seria {base}; limite de classe (liberdades, governança ou poucos dados)"
CALIBRACAO: dict = {}       # taxas históricas de crise por classe e por nível de risco bancário, preenchido por gerar()


def medias(linhas, chave) -> dict:
    grupos = {}
    for l in linhas:
        if l["classificado"]:
            grupos.setdefault(l[chave], []).append(l)
    out = {}
    for g, ls in grupos.items():
        out[g] = {b: (statistics.mean(v) if (v := [float(x[f"bloco_{b}"]) for x in ls if x[f"bloco_{b}"]]) else None)
                  for b in AREAS}
        out[g]["score"] = statistics.mean(float(x["score"]) for x in ls)
    return out


# ---------------------------------------------------------------- página principal

def mapa_svg(raiz: pathlib.Path, linhas, prefixo="paises/") -> tuple[str, list]:
    f = raiz / "dados" / "mapa_mundo.json"
    if not f.exists():
        return "", []
    m = json.loads(f.read_text(encoding="utf-8"))
    por_iso = {l["iso3"]: l for l in linhas}
    caminhos = []
    for iso, d in m["paises"].items():
        l = por_iso.get(iso)
        if l and l["classificado"]:
            k = CLASSES.index(l["base"])
            tip = f'{l["nome_pt"]}: {l["classe_final"]}, nota {_n(l["score"])}'
            caminhos.append(f'<a href="{prefixo}{iso}.html" aria-label="{html.escape(tip)}"><path class="m{k}" d="{d}">'
                            f'<title>{html.escape(tip)}</title></path></a>')
        elif l:
            tip = f'{l["nome_pt"]}: sem dados suficientes'
            caminhos.append(f'<a href="{prefixo}{iso}.html" aria-label="{html.escape(tip)}"><path class="mna" d="{d}">'
                            f'<title>{html.escape(tip)}</title></path></a>')
        else:
            caminhos.append(f'<path class="mfora" d="{d}"><title>Sem dados no Banco Mundial</title></path>')
    fora_do_mapa = sorted([l for l in linhas if l["iso3"] not in m["paises"] and l["classificado"]],
                          key=lambda l: l["nome_pt"])
    svg = (f'<svg class="mapa" viewBox="{m["viewBox"]}" role="img" '
           f'aria-label="Mapa-múndi com a classe de cada país">{"".join(caminhos)}</svg>')
    return svg, fora_do_mapa


ASCII_DENSIDADE = " .:-=+*#%@"


@functools.lru_cache(maxsize=4)
def _mapa_ascii(caminho: str, colunas: int = 150) -> tuple[str, dict]:
    """Mapa-múndi em arte ASCII: a densidade de caracteres desenha os continentes (textura do herói).
    Devolve o texto e, para cada país, o centro da caixa em % da largura e altura do texto."""
    m = json.loads(pathlib.Path(caminho).read_text(encoding="utf-8"))
    x0, y0, w, h = (float(v) for v in m["viewBox"].split())
    cw = w / colunas
    ch = cw / 0.6                       # um carácter mono tem ~0,6 de largura por 1 de altura
    linhas_n = max(1, round(h / ch))
    arestas, centros = [], {}
    for iso, d in m["paises"].items():
        xs, ys = [], []
        for anel in re.findall(r"M([^MZ]+)Z?", d):
            pts = [tuple(map(float, p.split(","))) for p in anel.split("L") if p.strip()]
            for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
                if ay != by:
                    arestas.append((ax, ay, bx, by))
            xs += [p[0] for p in pts]
            ys += [p[1] for p in pts]
        if xs:
            centros[iso] = ((min(xs) + max(xs)) / 2 - x0) / w * 100, ((min(ys) + max(ys)) / 2 - y0) / h * 100
    sub = 4
    grelha = [[0.0] * colunas for _ in range(linhas_n)]
    for r in range(linhas_n):
        for k in range(sub):
            y = y0 + (r + (k + 0.5) / sub) * ch
            xs = sorted(ax + (y - ay) * (bx - ax) / (by - ay) for ax, ay, bx, by in arestas
                        if (ay <= y < by) or (by <= y < ay))
            for a, b in zip(xs[::2], xs[1::2]):        # regra par-ímpar
                ca, cb = (a - x0) / cw, (b - x0) / cw
                for c in range(max(0, int(ca)), min(colunas, int(cb) + 1)):
                    grelha[r][c] += max(0.0, min(cb, c + 1) - max(ca, c)) / sub
    n = len(ASCII_DENSIDADE) - 1
    texto = "\n".join("".join(ASCII_DENSIDADE[min(n, round(v * n))] for v in linha) for linha in grelha)
    return texto, centros


def legenda_classes(contagem=None) -> str:
    itens = []
    for k, c in enumerate(CLASSES):
        n = f" <span class='leg-n'>{contagem[c]}</span>" if contagem else ""
        itens.append(f'<li><span class="leg-cor m{k}b" aria-hidden="true"></span>{c}{n}</li>')
    itens.append('<li><span class="leg-cor mnab" aria-hidden="true"></span>Sem dados suficientes</li>')
    return '<ul class="legenda">' + "".join(itens) + "</ul>"


def pagina_inicio(raiz, linhas, ok, ano, taxas) -> str:
    contagem = {c: sum(1 for l in ok if l["base"] == c) for c in CLASSES}
    mapa, fora = mapa_svg(raiz, linhas)
    limites = [("Forte", 75, 100), ("Moderado", 55, 75), ("Intermediário", 40, 55), ("Frágil", 25, 40), ("Crítico", 0, 25)]
    escala = "".join(f'<span class="m{CLASSES.index(c)}b" style="width:{hi - lo}%" title="{c}: {lo} a {hi}"></span>'
                     for c, lo, hi in reversed(limites))
    escala_rot = "".join(f'<span style="width:{hi - lo}%">{lo}</span>' for c, lo, hi in reversed(limites)) + "<span>100</span>"
    classes = "".join(
        f'<tr><td>{selo(c)}</td><td class="num">{lo}–{hi}</td><td>{CLASSE_TXT[c]}</td>'
        f'<td class="num"><a href="explorar.html?classe={c}">{contagem[c]}</a></td></tr>' for c, lo, hi in limites)

    crit = [l for l in ok if l["base"] == "Crítico"]
    n_alerta = sum(1 for l in crit if classe_da_nota(float(l["score"])) != "Crítico")
    por_alertas = (f"A coluna “Nota” segue a regra geral. Dos {len(crit)} países Críticos, {n_alerta} estão nesta classe por "
                   f"causa de alertas graves e não da nota (por exemplo {html.escape(ex['nome_pt'])}, com nota "
                   f"{_nota(ex['score'])}). Cada ficha explica o motivo."
                   if crit and n_alerta and (ex := max(crit, key=lambda l: float(l["score"]))) else "")

    def lista(ls):
        return "".join(f'<li><a href="paises/{l["iso3"]}.html"><span>{html.escape(l["nome_pt"])}'
                       f'{" *" if l["dados_limitados"] else ""}</span>'
                       f'<span class="nota-peq">{_nota(l["score"])}</span></a></li>' for l in ls)
    bons = [l for l in ok if not l["dados_limitados"]]
    piores = sorted(ok, key=lambda l: float(l["score"]))[:5]
    destaques = (f'<div class="destaques"><div><h3>Notas mais altas</h3><ol class="lista-paises">{lista(bons[:5])}</ol></div>'
                 f'<div><h3>Notas mais baixas</h3><ol class="lista-paises">{lista(piores)}</ol></div></div>'
                 f'<p class="menor" style="margin-top:16px">Nas notas mais altas só entram países com dados para pelo menos '
                 f'{FIT_SHARE_BOM}% do que o método avalia. Nas mais baixas entram todos, porque os países em guerra têm '
                 f'muitas vezes menos dados; * = dados limitados, nota a ler com cautela.</p>')
    por_area = "".join(f'<a class="chip" href="explorar.html?ordem={b}">{AREAS[b][0]}</a>' for b in AREAS)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    nomes = json.dumps(sorted([[l["nome_pt"], l["iso3"]] for l in linhas]), ensure_ascii=False)
    total = sum(contagem.values()) or 1
    distrib = "".join(
        f'<span class="m{CLASSES.index(c)}b" style="width:{contagem[c] / total * 100:.2f}%" title="{c}: {contagem[c]}"></span>'
        for c in CLASSES)
    distrib_rot = "".join(
        f'<a href="explorar.html?classe={c}"><span class="leg-cor m{CLASSES.index(c)}b" aria-hidden="true"></span>'
        f'<strong>{contagem[c]}</strong> {c}</a>' for c in CLASSES)
    sem_nota = len(linhas) - len(ok)
    areas_cartoes = "".join(f'<li class="cartao"><span class="area-n">{k:02d}</span><h3>{nome}</h3><p>{txt}</p></li>'
                            for k, (nome, _, txt) in enumerate(AREAS.values(), 1))

    # textura do herói: mapa em ASCII, com um marcador no país de nota mais alta
    textura = ""
    f_mapa = raiz / "dados" / "mapa_mundo.json"
    if f_mapa.exists():
        ascii_txt, centros = _mapa_ascii(str(f_mapa))
        marca = ""
        if bons and bons[0]["iso3"] in centros:
            x, y = centros[bons[0]["iso3"]]
            marca = (f'<span class="heroi-marca" style="left:{x:.1f}%;top:{y:.1f}%"></span>'
                     f'<span class="heroi-local" style="left:{x:.1f}%;top:{y:.1f}%">1.º lugar · {html.escape(bons[0]["nome_pt"])} · '
                     f'nota {_nota(bons[0]["score"])}</span>')
        textura = f'<div class="heroi-ascii" aria-hidden="true"><div class="heroi-mapa"><pre>{ascii_txt}</pre>{marca}</div></div>'

    crises = forte_crit = ""
    servir_risco = ("Alertas graves — guerra, dívida subindo, inflação descontrolada, reservas se esgotando — aparecem "
                    "em cada ficha, e o método foi testado contra as crises de 2005 a 2021.")
    if taxas:
        servir_risco = (f"Testado com os dados de 2005 a 2021: dos países com nota Forte, {_n(taxas[0][1], 0)} em cada 100 "
                        f"tiveram uma crise de dívida ou de moeda nos 3 anos seguintes; dos Críticos, {_n(taxas[-1][1], 0)} em cada 100. "
                        '<a href="validacao.html">Como testamos</a>.')
        crises = (f'<div class="contraste"><div><span class="rotulo">Nota Forte</span><span class="contraste-n">{_n(taxas[0][1], 0)}'
                  f'<small>em 100</small></span><span>tiveram uma crise de dívida ou de moeda nos 3 anos seguintes.</span></div>'
                  f'<div><span class="rotulo">Nota Crítico</span><span class="contraste-n">{_n(taxas[-1][1], 0)}'
                  f'<small>em 100</small></span><span>tiveram uma crise de dívida ou de moeda nos 3 anos seguintes.</span></div></div>')
        forte_crit = ("<p>Contas feitas com a nota que cada país teria tido em cada ano entre 2005 e 2021, só com os "
                      'dados conhecidos na época. <a href="validacao.html">Como testamos o método</a>.</p>'
                      "<p>As crises bancárias são outra história: acontecem sobretudo em países ricos com crédito a "
                      "crescer rápido, que têm notas altas. Por isso cada ficha mostra à parte um "
                      '<a href="metodo.html#risco-bancario">risco de crise bancária</a>, que não conta para a nota.</p>')
    corpo = f"""
<section class="heroi">
{textura}
<div class="faixa heroi-in">
<p class="sobretitulo">Dados de {ano} · {len(ok)} países com nota</p>
<h1>Como está cada país, medido com dados públicos</h1>
<p class="abertura-txt">Uma nota de 0 a 100 e uma classe para cada país, calculadas com as mesmas regras para todos a
partir de cerca de 80 indicadores do Banco Mundial, do FMI, da OMS, da ONU e de outras fontes abertas. Cada ficha mostra o que pesa
na nota, de onde vem cada número e o que falta.</p>
<form class="procura" role="search" data-procura>
<label for="procura" class="sr">Procurar um país</label>
<input id="procura" list="lista-paises" placeholder="Nome do país" autocomplete="off">
<datalist id="lista-paises"></datalist>
<button type="submit">Abrir ficha</button>
</form>
<p class="menor abertura-ex">Por exemplo: <a href="paises/BRA.html">Brasil</a>, <a href="paises/PRT.html">Portugal</a>,
<a href="paises/AGO.html">Angola</a>, <a href="paises/MOZ.html">Moçambique</a>, <a href="paises/USA.html">Estados Unidos</a>.</p>
</div>
</section>
<script type="application/json" id="dados-nomes">{nomes}</script>

<section class="faixa">
<header class="cab-secao"><p class="rotulo">Para que serve</p><h2>Um retrato rápido e honesto de cada país</h2>
<p>Para quem lê as notícias, estuda, investe ou pensa em mudar de país e quer saber se um país está sólido,
melhorando ou piorando — sem ter que juntar dezenas de bases de dados.</p></header>
<ol class="cartoes">
<li class="cartao"><span class="area-n">01</span><h3>Perceber um país</h3><p>Não é um número solto: cada ficha mostra
área por área o que está bem e o que está mal, de onde vem cada dado e o que falta.</p></li>
<li class="cartao"><span class="area-n">02</span><h3>Comparar com as mesmas regras</h3><p>Os {len(ok)} países são medidos
da mesma forma, por isso dá para pôr lado a lado o Brasil, Portugal ou a média da região.</p></li>
<li class="cartao"><span class="area-n">03</span><h3>Ver sinais de risco a tempo</h3><p>{servir_risco}</p></li>
</ol>
</section>

<section class="faixa">
<header class="cab-secao"><p class="rotulo">Mapa {ano}</p><h2>O mundo em {ano}</h2>
<p>A cor de cada país é a sua classe. Toque num país para abrir a ficha.</p></header>
<div class="distrib" role="img" aria-label="{"; ".join(f"{c}: {contagem[c]} países" for c in CLASSES)}">{distrib}</div>
<div class="distrib-rot">{distrib_rot}</div>
<div class="mapa-caixa">{mapa}</div>
<p class="menor" style="margin-top:16px">{f"{sem_nota} territórios sem dados suficientes para ter nota (a cinzento-escuro). " if sem_nota else ""}Pequenos
demais para o mapa (têm nota, veja a ficha): {" · ".join(f'<a href="paises/{l["iso3"]}.html">{html.escape(l["nome_pt"])}</a>' for l in fora)}.</p>
</section>

<section class="faixa">
<header class="cab-secao"><p class="rotulo">Ranking {ano}</p><h2>Do mais sólido ao mais frágil</h2>
<p>Os cinco países com a nota mais alta e os cinco com a mais baixa.</p></header>
{destaques}
<div class="chips" aria-label="Ordenar por área">{por_area}</div>
<div class="botoes"><a class="botao" href="explorar.html">Todos os países</a><a class="botao sec" href="comparar.html">Comparar países</a><a class="botao sec" href="mudou.html">O que mudou</a></div>
</section>

<section class="faixa-azul" style="margin-top:88px">
<div class="faixa"><p>As mesmas regras para todos os países, cerca de 80 indicadores públicos, de fontes oficiais.</p>
<a href="metodo.html">Como funciona →</a></div>
</section>

<section class="faixa">
<header class="cab-secao"><p class="rotulo">Método</p><h2>O que entra na nota</h2>
<p>Nove áreas, cada uma com nota própria de 0 a 100. A nota geral é a média ponderada das áreas
(os pesos estão em <a href="metodo.html">Como funciona</a>).</p></header>
<ol class="cartoes">{areas_cartoes}</ol>
</section>

<section class="faixa">
<header class="cab-secao"><p class="rotulo">Classes</p><h2>O que quer dizer cada classe</h2>
<p>A classe segue a nota, com exceções. Um alerta grave — guerra, dívida em default, inflação
acima de 25%, reservas quase esgotadas, dívida pública alta e subindo, pagamento da dívida externa acima de 40% das
exportações ou moeda sob forte pressão — baixa a classe um degrau; dois ou mais levam a Crítico. E um país não passa
de Moderado sem liberdades e justiça mínimas, ou com dados para menos de 65% do que o método avalia.</p></header>
<div class="escala" aria-hidden="true">{escala}</div>
<div class="escala-rot" aria-hidden="true">{escala_rot}</div>
<div class="tabela"><table class="classes-tab"><thead><tr><th>Classe</th><th class="num">Nota</th><th>O que quer dizer</th>
<th class="num">Países</th></tr></thead><tbody>{classes}</tbody></table></div>
<p class="menor">{por_alertas}</p>
</section>

<section class="faixa">
<header class="cab-secao"><p class="rotulo">Teste 2005–2021</p><h2>A nota antecipa crises?</h2></header>
{crises}
{forte_crit}
</section>

<section class="faixa">
<header class="cab-secao"><p class="rotulo">Perguntas</p><h2>Perguntas frequentes</h2></header>
<div class="faq">{faq}</div>
</section>
"""
    return pagina(f"{NOME_SITE}: como está cada país, em dados", corpo, ativo="inicio")


# ---------------------------------------------------------------- explorar e comparar

LEITURAS = {"eco": ("Economia e finanças", ["A", "B", "C", "D"]),
            "soc": ("Sociedade e instituições", ["E", "F1", "F2", "G", "H"])}


def leituras(r: dict) -> dict[str, float | None]:
    """As duas leituras da ficha: média das áreas econômicas e das restantes, com os pesos e a cobertura do método
    (a mesma conta da nota geral, só com metade das áreas). Não mudam a nota nem a classe."""
    res = r["central"]["blocos"]
    peso = {bl.id: bl.peso for bl in r["blocos"]}
    out = {}
    for k, (_, bs) in LEITURAS.items():
        num = den = 0.0
        for b in bs:
            v = res.get(b)
            if v and v.get("ajustado") is not None and v.get("cobertura"):
                num += peso[b] * v["cobertura"] * v["ajustado"]
                den += peso[b] * v["cobertura"]
        out[k] = num / den if den else None
    return out


def leituras_html(lt: dict, areas: dict | None = None) -> str:
    eco, soc = lt.get("eco"), lt.get("soc")
    if eco is None or soc is None:
        return ""
    if eco >= 60 and soc >= 60:
        frase = "As duas frentes estão, em média, acima de 60: economia e finanças, e sociedade e instituições."
    elif eco >= 60:
        frase = "A economia e as finanças estão em ordem, mas a sociedade e as instituições ficam para trás."
    elif soc >= 60:
        frase = "A sociedade e as instituições estão melhor do que a economia e as finanças, que são mais frágeis."
    else:
        frase = "Fragilidades nas duas frentes: na economia e finanças e na sociedade e instituições."
    # uma média boa pode esconder uma área muito fraca (ex.: Brasil, governança e justiça 32 com a sociedade a 65)
    fracas = sorted(((v, b) for b, v in (areas or {}).items() if v is not None and v < 40))
    if fracas and (eco >= 60 or soc >= 60):
        frase += (" Mas a média esconde " + ("uma área fraca: " if len(fracas) == 1 else "áreas fracas: ")
                  + _lista_pt([f"{area_min(b)} ({_n(v, 0)})" for v, b in fracas]) + ".")
    blocos = "".join(
        f'<div><p class="rotulo">{LEITURAS[k][0]}</p><p class="area-nota leitura-n">{_n(v, 0)}</p>'
        f'<div class="area-barra">{barra(v, leitura(v)[1])}</div>'
        f'<p class="menor">{"Áreas 1 a 4: economia, preços e bancos, contas do Estado, exterior." if k == "eco" else "Áreas 5 a 9: trabalho e vida, Estado, governança, população, liberdades."}</p></div>'
        for k, v in (("eco", eco), ("soc", soc)))
    return (f'<div class="leituras"><h2>Duas leituras da mesma nota</h2><p>{frase}</p><div class="leituras-par">{blocos}</div>'
            '<p class="menor">As duas são médias das áreas com os mesmos pesos da nota geral. Servem para ver de onde vem a '
            'nota; a classe continua sendo dada pela nota geral.</p></div>')


def dados_json(linhas) -> str:
    out = []
    for l in linhas:
        out.append({"i": l["iso3"], "n": l["nome_pt"], "r": l["regiao_pt"], "g": l["rend_pt"],
                    "s": _f(l["score"]) if l["classificado"] else None, "c": l["classe_final"] if l["classificado"] else "",
                    "k": CLASSES.index(l["base"]) if l["base"] else None,
                    "b": {**{b: _f(l[f"bloco_{b}"]) for b in AREAS}, **(l.get("leit") or {})},
                    "d": 1 if l.get("dados_limitados") else 0, "m": (l.get("rumo") or [""])[0], "mt": rumo_curto(l.get("rumo")),
                    "f": 1 if (RAIZ_SITE[0] / "dados" / "bandeiras" / f'{l["iso3"]}.svg').exists() else 0})
    return json.dumps(out, ensure_ascii=False)


def pagina_explorar(linhas, ano, descargas: str = "") -> str:
    opc = lambda xs: "".join(f'<option value="{html.escape(x)}">{html.escape(x)}</option>' for x in xs)
    ordens = ('<option value="s">Nota geral</option>'
              + "".join(f'<option value="{k}">{LEITURAS[k][0]} (áreas {"1–4" if k == "eco" else "5–9"})</option>' for k in LEITURAS)
              + "".join(f'<option value="{b}">{AREAS[b][0]}</option>' for b in AREAS))
    corpo = f"""
<section class="faixa secao">
<h1>Explorar os países</h1>
<p class="lead">Todos os países com nota em {ano}. Ordene pela nota geral, por uma das duas leituras (economia e
finanças; sociedade e instituições) ou por uma área, e filtre por região, classe ou renda.</p>
<div class="filtros">
<label>Procurar<input id="q" type="search" placeholder="Nome do país" autocomplete="off"></label>
<label>Ordenar por<select id="ordem">{ordens}</select></label>
<details class="mais-filtros" id="mais-filtros"><summary>Mais filtros</summary><div class="filtros-extra">
<label>Região<select id="fr"><option value="">Todas</option>{opc(sorted(set(REGIOES.values())))}</select></label>
<label>Classe<select id="fc"><option value="">Todas</option>{opc(CLASSES)}</select></label>
<label>Renda<select id="fg"><option value="">Todas</option>{opc(RENDIMENTO.values())}</select></label>
<label>Rumo em 10 anos<select id="fm"><option value="">Todos</option>{opc(e for _, e in RUMOS)}</select></label>
</div></details>
</div>
<p class="menor" id="contagem" aria-live="polite"></p>
<ol class="ranking" id="ranking"></ol>
<p class="menor">Renda: grupos do Banco Mundial pela renda média por pessoa. Rumo: tendência da nota nos
últimos 10 anos (estável entre −3 e +3 pontos por década).</p>
{descargas}
</section>
<script type="application/json" id="dados-paises">{dados_json(linhas)}</script>
<script type="application/json" id="dados-areas">{json.dumps({**{b: AREAS[b][0] for b in AREAS}, **{k: v[0] for k, v in LEITURAS.items()}}, ensure_ascii=False)}</script>
"""
    return pagina(f"Explorar os países — {NOME_SITE}", corpo, ativo="explorar")


def pagina_comparar(linhas) -> str:
    corpo = f"""
<section class="faixa secao">
<h1>Comparar países</h1>
<p class="lead">Escolha até três países e compare lado a lado, área por área.</p>
<div class="filtros" id="escolhas">
<label>País 1<select data-p="0"></select></label>
<label>País 2<select data-p="1"></select></label>
<label>País 3<select data-p="2"></select></label>
</div>
<div id="comparacao"></div>
</section>
<script type="application/json" id="dados-paises">{dados_json(linhas)}</script>
<script type="application/json" id="dados-areas">{json.dumps({b: [AREAS[b][0], ""] for b in AREAS}, ensure_ascii=False)}</script>
"""
    return pagina(f"Comparar países — {NOME_SITE}", corpo, ativo="comparar")


# ---------------------------------------------------------------- ficha de país

def grafico_historico(hist, iso: str = "") -> str:
    pts = [(a, s, c) for a, s, c in hist if s is not None]
    if len(pts) < 3:
        return ""
    a0, a1 = min(a for a, _, _ in hist), max(a for a, _, _ in hist)
    W, H, ml, mr, mt, mb = 640, 230, 34, 86, 12, 28
    x = lambda a: ml + (a - a0) / max(1, a1 - a0) * (W - ml - mr)
    y = lambda s: mt + (100 - s) / 100 * (H - mt - mb)
    g = []
    for lim, nome in [(75, "Forte"), (55, "Moderado"), (40, "Intermediário"), (25, "Frágil")]:
        g.append(f'<line class="g" x1="{ml}" x2="{W - mr}" y1="{y(lim):.1f}" y2="{y(lim):.1f}"/>')
    for (lo, hi), nome in zip([(75, 100), (55, 75), (40, 55), (25, 40), (0, 25)], CLASSES):
        g.append(f'<text class="gl" x="{W - mr + 8}" y="{(y(lo) + y(hi)) / 2 + 4:.1f}">{nome}</text>')
    for s in (0, 50, 100):
        g.append(f'<text class="ax" x="{ml - 6}" y="{y(s) + 4:.1f}" text-anchor="end">{s}</text>')
    for a in range(a0, a1 + 1):
        if a % 5 == 0 or a == a1:
            g.append(f'<text class="ax" x="{x(a):.1f}" y="{H - 8}" text-anchor="middle">{a}</text>')
    seg, segs = [], []
    for a, s, c in hist:
        if s is None:
            if seg:
                segs.append(seg)
            seg = []
        else:
            seg.append((a, s, c))
    if seg:
        segs.append(seg)
    for sg in segs:
        g.append('<polyline class="linha" points="' + " ".join(f"{x(a):.1f},{y(s):.1f}" for a, s, _ in sg) + '"/>')
    vetos = HIST_VETOS.get(iso, {})
    porque = {a: porque_classe(c, s, vetos.get(a, [])) for a, s, c in pts}
    for a, s, c in pts:
        g.append(f'<circle class="ponto{" desvio" if porque[a] else ""}" cx="{x(a):.1f}" cy="{y(s):.1f}" r="4">'
                 f'<title>{a}: nota {_n(s)} — {html.escape(c)}{" (" + html.escape(porque[a]) + ")" if porque[a] else ""}'
                 f'</title></circle>')
    a_ult, s_ult, _ = pts[-1]
    g.append(f'<text class="rot" x="{x(a_ult) - 6:.1f}" y="{y(s_ult) - 10:.1f}" text-anchor="end">{_n(s_ult, 0)}</text>')
    n_desvio = sum(1 for v in porque.values() if v)
    col = lambda a: (f"<td class=\"menor\">{html.escape(porque[a][:1].upper() + porque[a][1:])}</td>" if n_desvio else "")
    tabela = "".join(f"<tr><td>{a}</td><td>{_n(s)}</td><td>{html.escape(c)}</td>{col(a)}</tr>" for a, s, c in pts)
    return (f'<svg class="hist" viewBox="0 0 {W} {H}" role="img" aria-label="Evolução da nota de {a0} a {a1}">'
            + "".join(g) + "</svg>"
            + (f'<p class="menor">Pontos vazios: anos em que a classe não é a que a nota daria sozinha — um alerta '
               f'grave (guerra, dívida, inflação…) baixa a classe um degrau, dois ou mais levam a Crítico. '
               f'Os motivos estão na tabela.</p>' if n_desvio else "")
            + f'<details class="menor"><summary>Ver os valores em tabela</summary><div class="tabela"><table>'
              f"<thead><tr><th>Ano</th><th>Nota</th><th>Classe</th>{'<th>Por que esta classe</th>' if n_desvio else ''}</tr></thead>"
              f"<tbody>{tabela}</tbody></table></div></details>")


ANOS_ATIPICOS = {2020, 2021}     # pandemia: não servem de ponto de partida para comparar


def _variacao(pts: list, ano_ref: int, anos: int = 5):
    """(ano de partida, diferença) entre o valor de há `anos` anos e o último. Se esse ano for da pandemia,
    compara com o último ano anterior (2019); exige dado no ano de partida ou até 2 anos antes."""
    pts = {a: v for a, v in pts if v is not None and a <= ano_ref}
    if len(pts) < 2:
        return None
    ult = max(pts)
    alvo = ano_ref - anos
    while alvo in ANOS_ATIPICOS:
        alvo -= 1
    cand = [a for a in pts if alvo - 2 <= a <= alvo and a not in ANOS_ATIPICOS]
    if not cand or max(cand) >= ult:
        return None
    a0 = max(cand)
    return a0, pts[ult] - pts[a0]


RUMOS = [(8, "melhorando rápido"), (3, "melhorando"), (-3, "estável"), (-8, "piorando"), (None, "piorando rápido")]


def rumo(hist, ano_ref: int, anos: int = 10):
    """Rumo da nota nos últimos `anos` anos: tendência linear em pontos por década (menos sensível a um ano mau que
    a diferença entre dois anos). Exige pelo menos 8 anos com nota. Devolve (etiqueta, pontos por década, ano
    inicial, nota inicial, nota final) ou None."""
    pts = {a: s for a, s, *_ in hist if s is not None and ano_ref - anos <= a <= ano_ref}
    if len(pts) < 8 or ano_ref not in pts:
        return None
    xs = sorted(pts)
    mx, my = sum(xs) / len(xs), sum(pts.values()) / len(xs)
    dec = 10 * sum((x - mx) * (pts[x] - my) for x in xs) / sum((x - mx) ** 2 for x in xs)
    etiqueta = next(e for lim, e in RUMOS if lim is None or dec >= lim)
    recente = pts[ano_ref] - pts[ano_ref - 2] if ano_ref - 2 in pts else 0
    ressalva = ("recuperando" if dec <= -3 and recente >= 5 else "recuando" if dec >= 3 and recente <= -5 else "")
    return etiqueta, dec, xs[0], pts[xs[0]], pts[ano_ref], ressalva


def rumo_curto(rm) -> str:
    return rm[0] + (f", mas {rm[5]}" if rm[5] else "") if rm else ""


def rumo_txt(rm) -> str:
    if not rm:
        return ""
    e, dec, a0, v0, v1, ress = rm
    sinal = "+" if dec >= 0 else "−"
    extra = (f" Mas nos últimos dois anos a nota {'subiu' if ress == 'recuperando' else 'desceu'} 5 pontos ou mais: "
             f"{'está se recuperando' if ress == 'recuperando' else 'está recuando'}." if ress else "")
    return (f"<strong>{e.capitalize()}</strong> nos últimos 10 anos: a tendência é de {sinal}{_n(abs(dec), 0)} pontos por "
            f"década (a nota passou de {_n(v0, 0)} em {a0} para {_n(v1, 0)}).{extra} Conta a linha que melhor passa por todos os "
            "anos, para que um ano excepcional não decida o rumo. Entre −3 e +3 pontos por década é estável; ±8 ou mais é "
            "rápido.")


REGIAO_COM_ARTIGO = {
    "Ásia Oriental e Pacífico": "da Ásia Oriental e Pacífico", "Europa e Ásia Central": "da Europa e Ásia Central",
    "América Latina e Caribe": "da América Latina e Caribe", "Oriente Médio e Norte da África": "do Oriente Médio e Norte da África",
    "América do Norte": "da América do Norte", "Ásia do Sul": "da Ásia do Sul", "África Subsaariana": "da África Subsaariana",
}


def resumo_texto(l, r, hist, med_reg: dict | None = None, hist_areas: dict | None = None) -> str:
    """Resumo da ficha montado por regras, conforme o caso: regra da classe, comparação com a região,
    áreas forte e fraca (com números) e o que mais mudou nos últimos 5 anos."""
    from .paginas_extra import VETO_CURTO
    nome = l["nome_pt"]
    nota = float(l["score"])
    ano_ref = int(r["ano_referencia"])
    blocos = {b: v["ajustado"] for b, v in r["central"]["blocos"].items() if v["ajustado"] is not None and b in AREAS}
    partes = []
    cls = l["classe_final"]
    c0 = (r.get("classificacao") or [{}])[0]

    # 1. a classe, quando não resulta só da nota
    graves = [VETO_CURTO.get(v["id"], v["nome"]) for v in r["vetos"]
              if v["estado"] == "acionado" and v["categoria"] in ("macro", "existencial")]
    if " / " in cls:
        partes.append(f"A classe é <strong>{cls.replace(' / ', ' ou ')}</strong>, conforme o Estado continue "
                      f"ou não a funcionar normalmente apesar {'dos alertas graves' if len(graves) > 1 else 'do alerta grave'}"
                      + (f" ({_lista_pt(graves)})." if graves else "."))
    elif c0 and c0.get("base") and c0["base"] != c0.get("final"):
        motivo = []
        if c0.get("apos_teto") != c0["base"]:
            t = c0.get("teto") or ""
            quais = [x for x, chave in (("as liberdades quase inexistentes", "liberdades"),
                                        ("a governança muito fraca", "governança"),
                                        ("as instituições muito fracas", "instituições")) if chave in t]
            if "dados" in t:
                motivo.append(f"só há dados para {_n(r['fit_share'], 0)}% do que o método avalia, e sem ver as "
                              "áreas que faltam não se pode concluir que é Forte")
            else:
                motivo.append(f"{' e '.join(quais)} não {'deixam' if len(quais) > 1 or 'liberdades' in t else 'deixa'} "
                              "passar de Moderado" if quais else "uma área em situação crítica limita a classe")
        if c0.get("apos_teto") != c0["final"]:
            n = len(graves)
            motivo.append(("um alerta grave: " if n == 1 else f"{['', '', 'dois', 'três', 'quatro'][min(n, 4)] or n} "
                           "alertas graves: ") + _lista_pt(graves) if graves else "os alertas graves")
        partes.append(f"Pela nota ({_nota(nota)}) seria {c0['base']}, mas fica em <strong>{cls}</strong> por causa "
                      f"de {' e de '.join(motivo)}." if not any(m.startswith(("as ", "a ", "só ")) for m in motivo)
                      else f"Pela nota ({_nota(nota)}) seria {c0['base']}, mas fica em <strong>{cls}</strong> porque "
                      f"{' e por causa de '.join(motivo)}.")

    # 2. comparação com a região
    m = (med_reg or {}).get("score")
    if m is not None:
        dif = nota - m
        regiao = REGIAO_COM_ARTIGO.get(l["regiao_pt"], "de " + l["regiao_pt"])
        sujeito = f"Com nota {_n(nota, 0)}, fica" if not partes else "A nota fica"
        if abs(dif) < 3:
            partes.append(f"{sujeito.replace('fica', 'está')} em linha com a média {regiao} ({_n(m, 0)}).")
        else:
            partes.append(f"{sujeito} {_n(abs(dif), 0)} pontos {'acima' if dif > 0 else 'abaixo'} da média "
                          f"{regiao} ({_n(m, 0)}).")

    # 3. áreas forte e fraca
    if len(blocos) >= 3:
        ordem = sorted(blocos.items(), key=lambda kv: -kv[1])
        (bf, vf), (bw, vw) = ordem[0], ordem[-1]
        if vf - vw < 15:
            partes.append(f"As áreas estão equilibradas: vão de {_n(vw, 0)} ({area_min(bw)}) a {_n(vf, 0)} ({area_min(bf)}).")
        else:
            partes.append(f"A área mais forte é {area_min(bf)} ({_n(vf, 0)}); a mais fraca, {area_min(bw)} ({_n(vw, 0)}).")

    # 4. o que mudou nos últimos 5 anos
    var = _variacao([(a, s) for a, s, _ in hist], ano_ref)
    if var:
        a0, d = var
        desde = f"Desde {a0}" + (" (antes da pandemia)" if a0 < ano_ref - 5 and a0 + 1 in ANOS_ATIPICOS else "")
        if abs(d) < 2:
            partes.append(f"{desde}, a nota quase não mudou.")
        else:
            frase = f"{desde}, a nota {'subiu' if d > 0 else 'desceu'} {_n(abs(d), 0)} pontos"
            mov = []
            for b, pts in (hist_areas or {}).items():
                vb = _variacao(pts, ano_ref)
                if vb and (vb[1] > 0) == (d > 0) and abs(vb[1]) >= 5:
                    mov.append((abs(vb[1]), b, vb[1]))
            if mov:
                _, b, vb = max(mov)
                frase += f", sobretudo em {area_min(b)} ({'+' if vb > 0 else '−'}{_n(abs(vb), 0)})"
            partes.append(frase + ".")
    return " ".join(partes)


def dobra(titulo: str, conteudo: str, resumo: str = "") -> str:
    """Seção que abre e fecha (fechada por padrão), com o título como cabeçalho e um resumo de uma linha."""
    return (f'<details class="dobra"><summary><span class="dobra-tit"><h2>{titulo}</h2>'
            + (f'<span class="dobra-resumo">{html.escape(resumo)}</span>' if resumo else "")
            + f'</span></summary><div class="dobra-corpo">{conteudo}</div></details>')


def grafico_areas(hist_areas: dict | None, ano_ref: int) -> str:
    """Pequenos gráficos, um por área, com a nota de cada ano (escala fixa de 0 a 100)."""
    if not hist_areas:
        return ""
    W, H, mt, mb = 220, 100, 8, 16
    caixas = []
    for b in AREAS:
        pts = [(a, v) for a, v in (hist_areas.get(b) or []) if a <= ano_ref]
        if len(pts) < 3:
            continue
        a0, a1 = pts[0][0], pts[-1][0]
        x = lambda a: 4 + (a - a0) / max(1, a1 - a0) * (W - 40)
        y = lambda v: mt + (100 - v) / 100 * (H - mt - mb)
        linha = " ".join(f"{x(a):.1f},{y(v):.1f}" for a, v in pts)
        ult = pts[-1][1]
        var = _variacao(pts, ano_ref)          # mesmo ponto de partida que o resumo da ficha
        varx = "" if not var else f' <span class="menor">{"+" if var[1] >= 0 else "−"}{_n(abs(var[1]), 0)} desde {var[0]}</span>'
        caixas.append(
            f'<figure class="mini"><figcaption>{AREAS[b][0]}{varx}</figcaption>'
            f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{AREAS[b][0]}: de {_n(pts[0][1], 0)} em {a0} a {_n(ult, 0)} em {a1}">'
            f'<line class="g" x1="4" x2="{W - 36}" y1="{y(50):.1f}" y2="{y(50):.1f}"/>'
            f'<polyline class="linha" points="{linha}"/>'
            f'<circle class="ponto" cx="{x(a1):.1f}" cy="{y(ult):.1f}" r="3"/>'
            f'<text class="rot" x="{W - 30}" y="{y(ult) + 4:.1f}">{_n(ult, 0)}</text>'
            f'<text class="ax" x="4" y="{H - 2}">{a0}</text><text class="ax" x="{W - 36}" y="{H - 2}" text-anchor="end">{a1}</text>'
            f"</svg></figure>")
    if not caixas:
        return ""
    return ('<p class="menor">Linha do meio: nota 50. Todas as áreas na mesma escala, de 0 a 100.</p>'
            f'<div class="minis">{"".join(caixas)}</div>')


LIMITES = [(75, "Moderado", "Forte"), (55, "Intermediário", "Moderado"), (40, "Frágil", "Intermediário"), (25, "Crítico", "Frágil")]
IMPORTANTES = {"democracia": "democracia", "gini": "desigualdade", "pobreza_monetaria": "pobreza", "esperanca_vida": "expectativa de vida", "subnutricao": "fome", "informalidade": "emprego precário", "informalidade_oit": "emprego informal",
               "divida_publica": "dívida pública", "inflacao_ipc": "inflação", "saldo_fiscal": "saldo do orçamento",
               "reservas_meses": "reservas", "desemprego": "desemprego"}


def fronteira(score: float, classe: str, margem: float = 2.5, pode_subir: bool = True) -> str:
    """Texto quando a nota está a menos de `margem` pontos do corte entre duas classes."""
    if " / " in classe:
        return ""
    for corte, baixo, alto in LIMITES:
        if score < corte and not pode_subir:
            continue
        if abs(score - corte) < margem:
            return (f"No limite entre {baixo} e {alto}: a nota ({_n(score)}) está a menos de {_n(margem)} pontos do "
                    f"corte ({corte}). Pequenas mudanças nos dados podem mudar a classe.")
    return ""


def regime_de(entrada: dict):
    """(código 0–3, ano) do tipo de regime, se existir e for recente."""
    e = (entrada.get("dados") or {}).get("regime")
    if not e or e.get("valor") is None or entrada["ano_referencia"] - int(e.get("ano", 0)) > 3:
        return None
    return int(round(float(e["valor"]))), int(e["ano"])


def estimado(f) -> bool:
    """Valor imputado pela regra de imputação prudente (v6.9)."""
    return f.tipo == "triangulado" and "Imputação" in (f.fonte or "")


def faltas_importantes(r) -> tuple[list[str], list[str]]:
    """(indicadores importantes sem dado, indicadores importantes estimados a partir de países parecidos)."""
    folhas = {f.id: f for bl in r["blocos"] for ln in bl.linhas for f in ln.folhas}
    ok = {k for k, f in folhas.items() if f.estado in ("ok", "na")}
    faltam = [nome for k, nome in IMPORTANTES.items() if k in folhas and k not in ok]
    estimados = [nome for k, nome in IMPORTANTES.items() if k in folhas and folhas[k].estado == "ok" and estimado(folhas[k])]
    return faltam, estimados


def cartao_area(bid, bl, res, folhas) -> str:
    nome, ic, txt = AREAS[bid]
    s = res.get("ajustado") if res else None
    rot, cls = leitura(s)
    linhas = []
    for f in sorted(folhas, key=lambda f: -f.peso_global)[:4]:
        nm, fmt, d = INDIC.get(f.id, (f.nome, "{v}", 1))
        valor = fmt.format(v=_n(f.valor, d)) if isinstance(f.valor, (int, float)) else html.escape(str(f.valor))
        lr, lc = leitura(f.score)
        if estimado(f):
            valor += ' <span class="estimado" title="Sem dado recente: estimado a partir de países parecidos">estimado</span>'
        frase = frase_leigo(f.id, f.valor, lc)
        linhas.append(f'<li><span class="ind-nome">{nm}</span><span class="ind-valor">{valor}</span>'
                      + (f'<span class="ind-leigo">{html.escape(frase[:1].upper() + frase[1:])}.</span>' if frase else "")
                      + f'<span class="tag t-{lc}">{lr}</span></li>')
    sem = "" if linhas else '<p class="menor">Ainda sem dados automáticos para esta área.</p>'
    nota = f'<span class="area-nota">{_n(s, 0)}</span>' if s is not None else '<span class="area-nota na">—</span>'
    return (f'<article class="area-ficha"><header>'
            f'<div><h3>{nome}</h3><p class="menor">{txt}</p></div>{nota}</header>'
            f'<div class="area-barra">{barra(s, cls)}<span class="tag t-{cls}">{rot}</span></div>'
            f'<ul class="indicadores">{"".join(linhas)}</ul>{sem}</article>')


def notas_dados(entrada: dict | None) -> str:
    """Caixa com as correções manuais aos dados e as ressalvas dos eventos (revisão de dados de 2026)."""
    if not entrada:
        return ""
    itens = []
    for ind, e in (entrada.get("dados") or {}).items():
        if e.get("correcao"):
            nm = INDIC.get(ind, (ind.replace("_", " "),))[0]
            itens.append(f"<li><strong>{html.escape(nm)}</strong>: {html.escape(e['correcao'])}.</li>")
    ev = entrada.get("eventos") or {}
    nd = str(ev.get("nota_default") or "")
    if ev.get("default") not in (None, "nenhum") and "última edição" in nd:
        itens.append("<li><strong>Calote da dívida (default)</strong>: registrado na última base disponível (estado de "
                     "2024, Bank of Canada / Bank of England) e ainda não confirmado para o ano atual.</li>")
    elif nd.startswith("revisto"):
        itens.append(f"<li><strong>Calote da dívida (default)</strong>: {html.escape(nd[len('revisto: '):])}.</li>")
    if entrada.get("divida_predominante_fx"):
        porque = entrada.get("nota_divida_fx") or "declarado"
        itens.append(f"<li><strong>Dívida em moeda estrangeira</strong>: {html.escape(porque)}. Por isso o limite de "
                     "dívida pública é mais exigente (seguro até 25% do PIB, preocupante a partir de 50%).</li>")
    if entrada.get("grupo_divida") == "uniao_monetaria":
        itens.append("<li><strong>Dívida pública</strong>: avaliada com o critério da união monetária (UEMOA ou "
                     "CEMAC): preocupante a partir de 70% do PIB.</li>")
    if ev.get("conflito") not in (None, "nenhum") and "última edição" in str(ev.get("nota_conflito", "")):
        itens.append("<li><strong>Conflito armado</strong>: registrado na última base disponível da UCDP (ano anterior) "
                     "e ainda não confirmado para o ano atual.</li>")
    if ev.get("conflito_externo"):
        itens.append("<li><strong>Conflito armado</strong>: o país participa num conflito fora do seu território "
                     "(UCDP). Não conta como conflito no país.</li>")
    if not itens:
        return ""
    return ('<div class="caixa-info"><h2>Notas sobre os dados</h2><ul>' + "".join(itens) + "</ul>"
            '<p class="menor">Corrigimos à mão os dados das fontes quando estão comprovadamente errados. '
            'Ver <a href="../metodo.html#revisao">como revemos os dados</a>.</p></div>')


RAIZ_SITE = [pathlib.Path(".")]   # raiz do projeto, preenchida por gerar()
ATUALIZADO = ["—"]          # data do último cálculo do site, preenchida por gerar()
VERSAO_SITE = ["—", "—"]    # [versão do método, ano avaliado], preenchidos por gerar()
RENDA_CMP: dict = {}        # nota contra PIB per capita no backtest (backtest.comparar_com_renda)
IMPUT_PIOR = [0]            # países com um dado próprio antigo pior do que a estimativa (montar.imputar)
OSCILACAO_GERAL = [2.6]     # mudança anual mediana da nota em todos os países, preenchida por gerar()


def oscilacao(hist, ano_ref: int, anos: int = 10):
    """Mudança média (em valor absoluto) da nota de um ano para o seguinte nos últimos `anos` anos."""
    pts = {a: s for a, s, *_ in hist if s is not None and ano_ref - anos <= a <= ano_ref}
    difs = [abs(pts[a] - pts[a - 1]) for a in pts if a - 1 in pts]
    return sum(difs) / len(difs) if len(difs) >= 5 else None


def margem_curta(r) -> str:
    mc = r.get("monte_carlo")
    if not mc:
        return "sem margem calculada"
    lo, hi = round(mc["p05"]), round(mc["p95"])
    return f"{lo} a {hi}" if hi > lo else "menos de 1 ponto"


def margem_txt(r, classe: str) -> str:
    """Margem provável da nota (Monte Carlo sobre os valores estimados) e, se for o caso, a probabilidade da classe."""
    mc = r.get("monte_carlo")
    if not mc:
        return ""
    lo, hi = round(mc["p05"]), round(mc["p95"])
    txt = (f"entre {lo} e {hi} com o erro dos valores estimados" if hi > lo else "margem dos valores estimados inferior a 1 ponto")
    partes = [p for p in classe.split(" / ") if p in CLASSES]
    if len(partes) == 1 and not mc.get("nota"):
        p = mc["probabilidades"].get(partes[0], 0)
        if p < 0.9:
            txt += f" · {round(p * 100)}% de probabilidade de ser {partes[0]}"
    return (f'<p class="menor margem" title="Variação da nota quando os valores estimados (projeções e substitutos) '
            f'mudam dentro do seu erro provável. Ver “Como funciona”.">{txt}</p>')


@functools.lru_cache(maxsize=1)
def _fontes_outros() -> dict:
    from .__main__ import carregar_fontes
    return carregar_fontes().get("outros") or {}


TEMAS_OUTROS = [
    ("Pessoas e trabalho", ["populacao", "populacao_urbana", "participacao_trabalho", "desemprego_jovem", "salario_medio",
                            "salario_minimo", "parte_salarios", "rendimento_top10", "mulheres_parlamento"]),
    ("Educação, saúde e alimentação", ["pobreza_aprendizagem", "desnutricao_cronica", "inseguranca_alimentar",
                                       "despesa_saude", "despesa_educacao", "resultados_testes", "capital_humano"]),
    ("Economia e Estado", ["pib_usd", "inflacao_dezembro", "carga_fiscal", "despesa_militar", "investigacao", "poupanca",
                           "exportacoes", "materias_primas", "alta_tecnologia", "ied_entradas", "rendas_recursos",
                           "ajuda_externa", "spi", "pib_por_trabalhador"]),
    ("Bancos e dinheiro", ["conta_bancaria", "divida_privada_total", "massa_monetaria", "liquidez_bancos", "spread_juros",
                           "bolsa"]),
    ("Ambiente e infraestruturas", ["renovaveis", "co2_pc", "poluicao_ar", "stress_hidrico", "banda_larga"]),
]


def outros_html(entrada: dict | None, med_reg_outros: dict | None = None, regiao: str = "") -> str:
    """Dados de contexto (não entram na nota), por tema, com a mediana da região na mesma unidade."""
    outros = (entrada or {}).get("outros") or {}
    if not outros:
        return ""
    meta = _fontes_outros()
    med = med_reg_outros or {}
    vistos = {i for _, ids in TEMAS_OUTROS for i in ids}
    temas = TEMAS_OUTROS + [("Outros", [i for i in meta if i not in vistos])]
    blocos = []
    for tema, ids in temas:
        linhas = []
        for ind in ids:
            if ind not in outros or ind not in meta:
                continue
            spec, o = meta[ind], outros[ind]
            c = spec.get("casas", 1)
            linhas.append(f'<tr><th scope="row">{html.escape(spec["nome"])}<br><span class="menor">em '
                          f'{html.escape(spec["unidade"])}</span></th>'
                          f'<td class="num"><strong>{_n(o["valor"], c)}</strong></td><td class="num">{_n(med.get(ind), c)}</td>'
                          f'<td class="num menor">{o["ano"]}</td></tr>')
        if linhas:
            blocos.append(f'<tr class="linha-grupo"><th colspan="4">{tema}</th></tr>' + "".join(linhas))
    return ('<h2>Outros dados</h2><p class="menor">Informação de contexto do Banco Mundial, do FMI e da OIT. <strong>Não conta para a '
            f'nota.</strong> “Região” é o valor do meio entre os países da mesma região ({html.escape(regiao)}), na mesma unidade.</p>'
            '<div class="tabela"><table class="cmp outros"><thead><tr><th>Indicador</th><th class="num">Valor</th>'
            '<th class="num">Região</th><th class="num">Ano</th></tr></thead><tbody>'
            + "".join(blocos) + "</tbody></table></div>")


def medianas_outros(linhas, entradas: dict) -> dict:
    """{região: {indicador: mediana}} dos “outros dados”."""
    grupos = {}
    for l in linhas:
        for ind, o in ((entradas.get(l["iso3"]) or {}).get("outros") or {}).items():
            grupos.setdefault(l["regiao_pt"], {}).setdefault(ind, []).append(o["valor"])
    return {g: {i: statistics.median(v) for i, v in d.items()} for g, d in grupos.items()}


def calibracao(painel: pathlib.Path) -> dict:
    """Do painel do backtest: % de país-anos com default ou crise cambial nos 3 anos seguintes, por classe, e % com
    crise bancária por nível de risco bancário."""
    from .risco_bancario import NIVEIS
    with open(painel, encoding="utf-8") as f:
        ls = list(csv.DictReader(f))
    out = {"classe": {}, "rb": {}, "anos": None, "anos_rb": None, "vezes_default": None, "alerta_credito": None,
           "exemplo_2006": {}}
    q = [l for l in ls if l["qualquer"] in ("0", "1")]
    if q:
        out["anos"] = (min(int(l["ano"]) for l in q), max(int(l["ano"]) for l in q))
    for c in CLASSES:
        sub = [l for l in q if l["classe"] == c]
        if sub:
            out["classe"][c] = (100 * sum(l["qualquer"] == "1" for l in sub) / len(sub), len(sub))
    d = [l for l in ls if l["default"] in ("0", "1")]
    alto = [l for l in d if l["classe"] in ("Frágil", "Crítico")]
    bom = [l for l in d if l["classe"] in ("Forte", "Moderado")]
    if alto and bom and any(l["default"] == "1" for l in bom):
        ta = sum(l["default"] == "1" for l in alto) / len(alto)
        tb = sum(l["default"] == "1" for l in bom) / len(bom)
        out["vezes_default"] = ta / tb
    bb = [l for l in ls if l["bancaria"] in ("0", "1")]
    alertas = {"risco_bancario", "credito_rapido"}
    com = [l for l in bb if alertas & set((l.get("vetos_macro") or "").split(";"))]
    sem = [l for l in bb if not alertas & set((l.get("vetos_macro") or "").split(";"))]
    if com and sem:
        out["alerta_credito"] = (100 * sum(l["bancaria"] == "1" for l in com) / len(com),
                                 100 * sum(l["bancaria"] == "1" for l in sem) / len(sem))
    for l in ls:
        if l["iso3"] in ("IRL", "ESP") and l["ano"] == "2006":
            out["exemplo_2006"][l["iso3"]] = (float(l["score"]), l["classe"],
                                              bool(alertas & set((l.get("vetos_macro") or "").split(";"))))
    b = [l for l in ls if l.get("risco_bancario") not in (None, "") and l["bancaria"] in ("0", "1")]
    if b:
        out["anos_rb"] = (min(int(l["ano"]) for l in b), max(int(l["ano"]) for l in b))
        lims = [lim for lim, _ in NIVEIS]                       # [50, 25, 0]
        for i, (lim, nivel) in enumerate(NIVEIS):
            topo = lims[i - 1] if i else 1e9
            sub = [l for l in b if lim <= float(l["risco_bancario"]) < topo]
            if sub:
                out["rb"][nivel] = (100 * sum(l["bancaria"] == "1" for l in sub) / len(sub), len(sub))
    return out


def _em_cada_100(p: float) -> str:
    return "menos de 1 em cada 100" if p < 0.5 else f"{_n(p, 0)} em cada 100"


def significado_classe(classe: str) -> str:
    cal = CALIBRACAO.get("classe") or {}
    if classe not in cal or not CALIBRACAO.get("anos"):
        return ""
    a0, a1 = CALIBRACAO["anos"]
    extremos = "; ".join(f"{c}: {_em_cada_100(cal[c][0])}" for c in ("Forte", "Crítico") if c in cal and c != classe)
    return (f'<p class="significado">O que quer dizer <strong>{classe}</strong>: entre {a0} e {a1}, '
            f'{_em_cada_100(cal[classe][0])} países nesta classe deixaram de pagar a dívida ou sofreram uma forte desvalorização da moeda nos 3 anos '
            f'seguintes{f" ({extremos})" if extremos else ""}. É uma média do passado, não uma previsão para este país. '
            '<a href="../validacao.html">Como medimos</a></p>')


def risco_bancario_html(rb: dict | None, nome: str) -> str:
    from .risco_bancario import NIVEL_TXT
    titulo = '<h2>Risco de crise bancária</h2>'
    porque = ('<p class="menor">Indicador à parte: <strong>não conta para a nota</strong>. A nota mede a capacidade de '
              'pagar e de aguentar choques, mas as crises bancárias seguem outra lógica — acontecem quando o crédito '
              'cresce rápido demais, muitas vezes em países ricos e com notas altas (como em 2008).</p>')
    if not rb:
        return (f'<div class="risco-banc">{titulo}<p>Sem dados de crédito recentes suficientes para medir o risco '
                f'bancário de {html.escape(nome)}.</p>{porque}</div>')
    cal = CALIBRACAO.get("rb") or {}
    hist = ""
    if rb["nivel"] in cal and CALIBRACAO.get("anos_rb"):
        a0, a1 = CALIBRACAO["anos_rb"]
        outros = "; ".join(f"{NIVEL_TXT[n].lower()}: {_em_cada_100(cal[n][0])}" for n in ("baixo", "alto")
                           if n in cal and n != rb["nivel"])
        hist = (f'<p>Entre {a0} e {a1}, {_em_cada_100(cal[rb["nivel"]][0])} países com risco '
                f'{NIVEL_TXT[rb["nivel"]].lower()} tiveram uma crise bancária nos 3 anos seguintes'
                f'{f" ({outros})" if outros else ""}.</p>')
    itens = "".join(
        f'<li{" class=\"aviso-forte\"" if s["risco"] >= 50 else ""}>{s["nome"]}: '
        f'{s["formato"].format(v=_n(s["valor"], 0 if abs(s["valor"]) >= 10 else 1))} ({s["ano"]})'
        f'{" — em zona de risco" if s["risco"] >= 50 else ""}</li>' for s in rb["sinais"])
    n_risco = sum(1 for s in rb["sinais"] if s["risco"] >= 50)
    nota_media = ("" if not n_risco or rb["nivel"] == "alto" else
                  f'<p class="menor">O nível é a média dos {len(rb["sinais"])} sinais abaixo. '
                  f'{"Um está" if n_risco == 1 else f"{n_risco} estão"} em zona de risco, mas os outros compensam.</p>')
    return (f'<div class="risco-banc nivel-{rb["nivel"]}">{titulo}<p class="rb-nivel">{NIVEL_TXT[rb["nivel"]]} '
            f'<span class="menor">({_n(rb["indice"], 0)} em 100)</span></p>{hist}{nota_media}<ul>{itens}</ul>{porque}</div>')


# ---------------------------------------------------------------- mapa de localização e bandeira (fichas)

_NUM = re.compile(r"-?\d+(?:\.\d+)?")


@functools.lru_cache(maxsize=2)
def _geo(raiz: str):
    """Contornos de cada país partidos em polígonos com a sua caixa, e as coordenadas das capitais."""
    m = json.loads((pathlib.Path(raiz) / "dados" / "mapa_mundo.json").read_text(encoding="utf-8"))
    pols = {}
    for iso, d in m["paises"].items():
        lst = []
        for parte in d.split("M")[1:]:
            v = [float(x) for x in _NUM.findall(parte)]
            xs, ys = v[0::2], v[1::2]
            lst.append(("M" + parte, (min(xs), min(ys), max(xs), max(ys))))
        pols[iso] = lst
    f = pathlib.Path(raiz) / "dados" / "paises_geo.json"
    capitais = json.loads(f.read_text(encoding="utf-8"))["paises"] if f.exists() else {}
    return pols, capitais


def mapa_local(raiz: pathlib.Path, iso: str, nome: str, classe_css: str = "") -> str:
    """Mapa real do OpenStreetMap (incorporação oficial, sem chave) enquadrado no país, com um marcador na capital.
    O enquadramento vem do maior polígono do país em dados/mapa_mundo.json (sem o Alasca, a Guiana Francesa ou ilhas
    distantes); para territórios pequenos demais para esse mapa, centra-se na capital."""
    from .mapa import equal_earth_inversa
    if not (raiz / "dados" / "mapa_mundo.json").exists():
        return ""
    pols, capitais = _geo(str(raiz))
    cap = capitais.get(iso) or {}
    if iso in pols:
        _, (x0, y0, x1, y1) = max(pols[iso], key=lambda p: (p[1][2] - p[1][0]) * (p[1][3] - p[1][1]))
        e = 160.0                                      # unidades SVG por radiano (ver pipeline/mapa.py)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        norte, _ = equal_earth_inversa(cx / e, -y0 / e)
        sul, _ = equal_earth_inversa(cx / e, -y1 / e)
        _, oeste = equal_earth_inversa(x0 / e, -cy / e)
        _, leste = equal_earth_inversa(x1 / e, -cy / e)
    elif cap.get("lat") is not None:
        norte = sul = cap["lat"]
        oeste = leste = cap["lon"]
    else:
        return ""
    dlat, dlon = max(norte - sul, 3.0), max(leste - oeste, 4.0)
    mlat, mlon = (norte + sul) / 2, (oeste + leste) / 2
    s, n = max(mlat - dlat * 0.55, -85.0), min(mlat + dlat * 0.55, 85.0)
    w, l = max(mlon - dlon * 0.55, -180.0), min(mlon + dlon * 0.55, 180.0)
    marca = f"&marker={cap['lat']:.4f}%2C{cap['lon']:.4f}" if cap.get("lat") is not None else ""
    src = (f"https://www.openstreetmap.org/export/embed.html?bbox={w:.4f}%2C{s:.4f}%2C{l:.4f}%2C{n:.4f}"
           f"&layer=mapnik{marca}")
    zoom = max(2, min(12, round(math.log2(360 / max(dlon * 1.4, dlat * 2.8)))))
    lat_c, lon_c = (cap["lat"], cap["lon"]) if cap.get("lat") is not None else (mlat, mlon)
    grande = (f"https://www.openstreetmap.org/?mlat={lat_c:.4f}&mlon={lon_c:.4f}#map={zoom}/{mlat:.4f}/{mlon:.4f}"
              if marca else f"https://www.openstreetmap.org/#map={zoom}/{mlat:.4f}/{mlon:.4f}")
    return (f'<figure class="mapa-local"><iframe src="{html.escape(src)}" title="Mapa de {html.escape(nome)} '
            f'(OpenStreetMap)" loading="lazy"></iframe><figcaption>'
            + ("O marcador indica a capital. " if marca else "")
            + f'<a href="{html.escape(grande)}" rel="noopener">Abrir mapa maior no OpenStreetMap</a></figcaption></figure>')


def bandeira(raiz: pathlib.Path, iso: str, prefixo: str = "../") -> str:
    if not (raiz / "dados" / "bandeiras" / f"{iso}.svg").exists():
        return ""
    return f'<img class="bandeira" src="{prefixo}bandeiras/{iso}.svg" alt="" width="48" height="36">'


def idade_dados(r) -> tuple[int, int] | None:
    """(ano mediano dos dados usados na nota, nº de indicadores) — só os indicadores com dados (estado ok)."""
    anos = sorted(f.ano for bl in r["blocos"] for ln in bl.linhas for f in ln.folhas
                  if f.estado == "ok" and f.score is not None and isinstance(f.ano, int))
    return (anos[(len(anos) - 1) // 2], len(anos)) if anos else None


def idade_dados_curta(r) -> str:
    i = idade_dados(r)
    if not i or i[0] >= int(r["ano_referencia"]):
        return ""
    return (f' · <span title="Cada fonte publica com atraso: metade dos {i[1]} indicadores usados é de {i[0]} ou '
            f'anterior. Cada número na ficha diz o seu ano.">metade dos dados é de {i[0]} ou antes</span>')


def pagina_pais(l, r, md, hist, med_reg, med_rend, regime=None, entrada=None, med_outros=None) -> str:
    nome = l["nome_pt"]
    res = {**r["central"]["blocos"], **(r.get("coesao") or {}).get("blocos", {})}
    folhas = {bl.id: [f for ln in bl.linhas for f in ln.folhas if f.estado == "ok" and f.score is not None]
              for bl in r["blocos"]}
    cab = (f'<p class="migalhas"><a href="../index.html">Início</a> › <a href="../explorar.html">Explorar</a> › {html.escape(nome)}</p>'
           f'<h1 class="pais-titulo">{bandeira(RAIZ_SITE[0], l["iso3"])}<span>{html.escape(nome)}</span></h1>'
           f'<p class="menor">{html.escape(l["regiao_pt"])} · renda {l["rend_pt"].lower()}'
           + (f' · regime: <span title="Classificação Regimes of the World (V-Dem), {regime[1]}">{REGIME_TXT[regime[0]]}</span>'
              if regime else "")
           + f' · ano avaliado {r["ano_referencia"]}{idade_dados_curta(r)}</p>')
    if not l["classificado"]:
        com = [area_min(b) for b, v in res.items() if b in AREAS and v.get("cobertura") and v["cobertura"] >= 0.5]
        if "econômicos" in (r.get("motivo_condicional") or "") and len(com) >= 5:
            explica = (f"<p>Há dados em {len(com)} áreas ({_lista_pt(com)}), mas faltam os dados econômicos centrais: "
                       f"{html.escape(nome)} não publica com regularidade inflação, contas do Estado, dívida ou reservas. "
                       "Uma nota feita só com indicadores sociais e políticos pareceria mais precisa do que é — por isso "
                       "não a damos. Abaixo está o que se sabe, área por área.</p>")
        else:
            explica = (f"<p>Para dar uma nota exigimos dados suficientes em pelo menos 5 das 9 áreas, uma delas "
                       f"econômica. Para {html.escape(nome)} só há dados suficientes em {len(com)}"
                       f"{': ' + _lista_pt(com) if com else ''}. "
                       "Isto acontece com microestados, territórios e países que deixaram de publicar estatísticas.</p>")
        graves = [v for v in r["vetos"] if v["estado"] == "acionado" and v["categoria"] != "alerta"]
        alerta = ("" if not graves else '<div class="avisos grave"><h2>Alertas graves</h2><ul>'
                  + "".join(f'<li class="aviso-forte">{VETO_TXT.get(v["id"], v["nome"])}</li>' for v in graves)
                  + "</ul></div>")
        corpo = (cab + mapa_local(RAIZ_SITE[0], l["iso3"], nome, "mna")
                 + '<div class="caixa-info"><h2>Sem dados suficientes para dar uma nota</h2>' + explica + "</div>"
                 + alerta + risco_bancario_html(l.get("rb"), nome) + notas_dados(entrada)
                 + '<h2>O que se sabe</h2><div class="areas-ficha">'
                 + "".join(cartao_area(b, None, res.get(b), folhas.get(b, [])) for b in AREAS if b in res)
                 + "</div>" + outros_html(entrada, med_outros, l["regiao_pt"])
                 + f'<p><a class="botao sec" href="../dados/paises/{l["iso3"]}.csv" download>Baixar os dados deste país '
                   f'(CSV)</a></p>')
        return pagina(f"{nome} — {NOME_SITE}", f'<section class="faixa secao">{corpo}</section>', raiz="../")

    score = float(l["score"])
    vetos = [v for v in r["vetos"] if v["estado"] == "acionado" and v["categoria"] != "alerta"]
    alertas = [v for v in r["vetos"] if (v["alerta"] and v["estado"] != "acionado")
               or (v["estado"] == "acionado" and v["categoria"] == "alerta")]
    fs = r["fit_share"]
    qual = "boa" if fs >= 65 else "razoável" if fs >= 55 else "limitada"
    c0 = (r.get("classificacao") or [{}])[0]
    limite = (fronteira(score, l["classe_final"], pode_subir=not c0.get("teto"))
              if c0.get("base") == c0.get("final") else "")
    topo = (f'<div class="pais-topo"><div class="pais-nota"><div class="nota-grande">{_nota(score)}</div>'
            f'<div class="menor">nota em 100</div>{margem_txt(r, l["classe_final"])}</div><div class="pais-classe">{selo(l["classe_final"], True)}'
            f'<p class="menor">{l["pos"]}.º de {l["_total"]} países</p>'
            + (f'<p class="rumo">Rumo: {rumo_curto(l["rumo"])}</p>' if l.get("rumo") else "") + '</div></div>'
            + (f'<p class="fronteira">↔ {limite}</p>' if limite else "") + mapa_local(RAIZ_SITE[0], l["iso3"], nome))
    resumo = f'<p class="resumo">{resumo_texto(l, r, hist, med_reg, HIST_AREAS.get(l["iso3"]))}</p>'
    avisos = ""
    if vetos:
        avisos += ('<div class="avisos grave"><h2>Alertas graves</h2><ul>'
                   + "".join(f'<li class="aviso-forte">{VETO_TXT.get(v["id"], v["nome"])}</li>' for v in vetos)
                   + "</ul></div>")
    if alertas:
        avisos += ('<div class="avisos"><h2>A acompanhar</h2><ul>'
                   + "".join(f'<li>{alerta_txt(v)}</li>' for v in alertas) + "</ul></div>")
    areas = "".join(cartao_area(b, None, res.get(b), folhas.get(b, [])) for b in AREAS if b in res)
    linhas_cmp = []
    for b in AREAS:
        if b not in res:
            continue
        s = res[b].get("ajustado")
        mr, mg = med_reg.get(b), med_rend.get(b)
        linhas_cmp.append(f"<tr><th scope='row'>{AREAS[b][0]}</th><td class='num'><strong>{_n(s, 0)}</strong></td>"
                          f"<td class='num'>{_n(mr, 0)}</td><td class='num'>{_n(mg, 0)}</td></tr>")
    comparacao = (f'<p class="menor">Média dos países da mesma região '
                  f'({html.escape(l["regiao_pt"])}) e do mesmo grupo de renda ({l["rend_pt"].lower()}).</p>'
                  f'<div class="tabela"><table class="cmp"><thead><tr><th>Área</th><th class="num">{html.escape(nome)}</th>'
                  f'<th class="num">Região</th><th class="num">Renda {l["rend_pt"].lower()}</th></tr></thead><tbody>'
                  f'<tr><th scope="row">Nota geral</th><td class="num"><strong>{_nota(score)}</strong></td>'
                  f'<td class="num">{_n(med_reg.get("score"), 0)}</td><td class="num">{_n(med_rend.get("score"), 0)}</td></tr>'
                  + "".join(linhas_cmp) + "</tbody></table></div>"
                  f'<p><a class="botao sec" href="../comparar.html?p={l["iso3"]}">Comparar {html.escape(nome)} com outro país</a></p>')
    comparacao = dobra("Comparado com outros países", comparacao,
                       f'média da região {_n(med_reg.get("score"), 0)} · do grupo de renda {_n(med_rend.get("score"), 0)}')
    hist_html = grafico_historico(hist, l["iso3"])
    evol = dobra("Evolução da nota",
                 '<p class="menor">Nota calculada para cada ano com os dados disponíveis nesse ano.</p>'
                 + (f'<p>{rumo_txt(l.get("rumo"))}</p>' if l.get("rumo") else "") + hist_html,
                 f'rumo: {rumo_curto(l["rumo"])}' if l.get("rumo") else "") if hist_html else ""
    areas_hist = grafico_areas(HIST_AREAS.get(l["iso3"]), int(r["ano_referencia"]))
    por_area = dobra("Evolução por área", areas_hist, "um gráfico por área") if areas_hist else ""
    osc = oscilacao(hist, int(r["ano_referencia"]))
    precisao = (f"<p><strong>Quão precisa é a nota?</strong> A margem junto à nota ({margem_curta(r)}) mede só o erro dos "
                f"valores estimados. Há outra fonte de variação: os dados mudam todos os anos e as fontes revêem-nos. Nos "
                f"últimos 10 anos, a nota deste país mudou em média {_n(osc, 1)} pontos de um ano para o outro "
                f"(em todos os países, {_n(OSCILACAO_GERAL[0], 1)}). Por isso, diferenças de 2 ou 3 pontos entre países "
                "ou entre anos não querem dizer muito; o rumo de 10 anos é mais confiável do que a mudança de um ano.</p>"
                if osc is not None else "")
    qualidade = (f'<h2>Cobertura dos dados: {qual}</h2><p>Usamos dados para {_n(fs, 0)}% do que o método avalia '
                 f"(nenhum país passa de {COBERTURA_MAX[0]}%, porque alguns indicadores ainda não são automáticos). "
                 "O resto são indicadores por automatizar, sem dados recentes ou estimados. "
                 "Quanto mais baixa esta porcentagem, mais a nota deve ser lida com cautela.</p>"
                 + (f"<p><strong>Faltam dados importantes:</strong> {_lista_pt(faltas)}. Quando faltam, a nota usa só o "
                    "que existe.</p>" if (faltas := faltas_importantes(r)[0]) else "")
                 + (f"<p><strong>Estimados (o país não publica dados recentes):</strong> {_lista_pt(est)}. Usamos um valor "
                    "prudente — o do quarto pior entre os países parecidos — para reduzir a vantagem de não publicar dados. "
                    "Quando o país tem um dado próprio mais antigo, ele aparece ao lado da estimativa; às vezes é pior "
                    "do que ela (ver “Como funciona”).</p>"
                    if (est := faltas_importantes(r)[1]) else "") + precisao)
    from .documento import tabela_decomposicao
    calculo = (f'<details class="tecnico"><summary>Como se chega à nota {_nota(score)}</summary>'
               f'<p>Cada área tem uma nota de 0 a 100 (a média dos seus indicadores). A nota geral é a média das áreas '
               f'com os pesos do método. <a href="../metodo/tecnico.html#exemplo">Exemplo completo, indicador por indicador</a>.</p>'
               f'{tabela_decomposicao(r, nome)}</details>')
    tecnico = calculo + (f'<details class="tecnico"><summary>Ver detalhes técnicos (todos os indicadores, fontes e anos)</summary>'
               f'{md_para_html(md, saltar_titulo=True)}</details>')
    csv_link = (f'<p><a class="botao sec" href="../dados/paises/{l["iso3"]}.csv" download>Baixar os dados deste país '
                f'(CSV)</a></p>')
    corpo = (cab + topo + resumo + significado_classe(l["classe_final"]) + leituras_html(l.get("leit") or {}, {b: _f(l[f"bloco_{b}"]) for b in AREAS}) + avisos
             + risco_bancario_html(l.get("rb"), nome) + notas_dados(entrada) + f'<h2>As áreas, uma a uma</h2><div class="areas-ficha">{areas}</div>'
             + outros_html(entrada, med_outros, l["regiao_pt"]) + evol + por_area + comparacao + qualidade + tecnico + csv_link)
    return pagina(f"{nome} — {NOME_SITE}", f'<section class="faixa secao pais">{corpo}</section>', raiz="../",
                  descricao=f"{nome}: nota {_nota(score)} em 100, classe {l['classe_final']}. Retrato do país em dados.")


# ---------------------------------------------------------------- método e validação

PORQUE_PESO = {
    "A": "O crescimento muda muito de um ano para o outro e depende do ciclo econômico; mais peso tornava a nota mais "
         "instável.",
    "B": "Sozinha, é das áreas que melhor antecipa crises de moeda. O risco de crise bancária tem um indicador à parte.",
    "C": "O saldo e a dívida do Estado decidem se o país consegue pagar o que deve.",
    "D": "Falta de dólares é a via clássica das crises nos países emergentes, por isso tem o maior peso do lado "
         "econômico — embora, sozinha, não seja das áreas que melhor antecipa crises no teste histórico.",
    "E": "É o que mais diretamente importa a quem vive no país; tem o maior peso do lado social.",
    "F1": "Parte do que mede já entra noutras áreas (os serviços básicos repetem as condições de vida), por isso pesa "
          "menos.",
    "F2": "Sozinha, é a área que melhor antecipa crises, mas anda muito a par da renda e das liberdades. Em vez "
          "de mais peso, funciona como freio: com governança muito fraca, o país não passa de Moderado.",
    "G": "O envelhecimento e a emigração pesam a prazo nas contas e no crescimento, mas não ajudam a antecipar crises "
         "de dívida ou de moeda.",
    "H": "Contam por si. Também funcionam como freio: sem liberdades mínimas, o país não passa de Moderado.",
}


def limite_imputacao() -> str:
    n = IMPUT_PIOR[0]
    if not n:
        return ""
    return (f" Limite conhecido: para {n} {'país' if n == 1 else 'países'}, o último dado do próprio país (antigo demais "
            "para entrar na nota) é pior do que a estimativa. A ficha mostra esse "
            "dado ao lado; a correção fica para a próxima versão do método, que está congelada até o "
            '<a href="metodo/tecnico.html#teste-futuro">teste com anos novos</a>.')


def pagina_metodo(cfg, versao, versao_doc=None) -> str:
    versao_doc = versao_doc or versao
    pesos = "".join(
        f'<tr><td>{AREAS[b][0]}</td><td>{AREAS[b][2]}'
        + (f'<span class="porque-peso">Por que {_n(v["peso"], 0)}%: {PORQUE_PESO[b]}</span>' if b in PORQUE_PESO else "")
        + f'</td><td class="num">{_n(v["peso"], 0)}%</td></tr>'
        for b, v in cfg["blocos"].items() if b in AREAS)
    corpo = f"""
<section class="faixa secao estreito">
<h1>Como funciona</h1>
<p class="lead">Em quatro passos, com as mesmas regras para todos os países.</p>
<ol class="passos">
<li><strong>Recolher dados públicos.</strong> Cerca de 80 indicadores do Banco Mundial (que reúne também dados da
OMS, da UNESCO e da OIT), do FMI e do Our World in Data (V-Dem, Freedom House, FAO, PNUD, entre outros), mais as
bases de conflitos armados (Universidade de Uppsala) e de calotes de dívida (Bank of Canada / Bank of
England). O site é recalculado quando os dados são atualizados; a maioria das fontes atualiza os dados uma vez por ano.</li>
<li><strong>Dar uma nota a cada indicador.</strong> Cada indicador tem um nível bom e um nível preocupante. Por
exemplo, inflação até 5% vale 100; a partir de 10% vale 0; entre os dois, a nota desce aos poucos.</li>
<li><strong>Juntar por área e no total.</strong> Os indicadores formam nove áreas, e as áreas formam a nota geral,
com estes pesos (<a href="sensibilidade.html">por que estes, e o que muda com outros</a>):</li>
</ol>
<div class="tabela"><table><thead><tr><th>Área</th><th>O que mede</th><th class="num">Peso</th></tr></thead>
<tbody>{pesos}</tbody></table></div>
<p class="menor">Os pesos são uma escolha sobre o que conta para um país ser sólido, não um resultado estatístico.
Perto de metade (48%) vai para a economia e as finanças, que antecipam as crises; o resto para as condições de vida, o Estado e
as instituições, porque um país não é sólido só por ter as contas em ordem. Testamos pesos iguais e três alternativas: a
ordem dos países quase não muda, e nenhuma alternativa antecipa melhor todos os tipos de crise
(<a href="sensibilidade.html">ver o teste</a>).</p>
<ol class="passos" start="4">
<li><strong>Aplicar os alertas graves.</strong> Algumas situações baixam a classe um degrau, seja qual for a nota
(dois ou mais levam a Crítico): guerra,
dívida em default, inflação acima de 25%, reservas abaixo de 2 meses de importações, forte pressão sobre a
moeda, dívida pública acima do nível preocupante e subindo, ou pagamento da dívida externa acima de 40% das exportações.</li>
</ol>
<h2>As classes</h2>
<div class="tabela"><table><thead><tr><th>Classe</th><th>Nota</th><th>O que quer dizer</th></tr></thead><tbody>
{"".join(f'<tr><td>{selo(c)}</td><td class="num">{lim}</td><td>{CLASSE_TXT[c]}</td></tr>' for c, lim in zip(CLASSES, ["75 a 100", "55 a 75", "40 a 55", "25 a 40", "0 a 25"]))}
</tbody></table></div>
<h2>Regras de justiça</h2>
<ul>
<li><strong>Dados faltantes não contam como zero — e quase nunca dão vantagem.</strong> Quando um país não publica
um dado importante (democracia, liberdades, desigualdade, pobreza, emprego), usamos um valor prudente: o do quarto
pior entre os países da mesma região e renda. Esse valor vale metade de um dado real na confiança da nota, e a
página do país o marca como “estimado”.{limite_imputacao()}</li>
<li><strong>Dados antigos ou estimados valem menos.</strong> Projeções e substituições baixam a confiança.</li>
<li><strong>Cada país é comparado com o que faz sentido.</strong> Por exemplo, o limite de dívida pública segura é
diferente para países ricos e para países em desenvolvimento.</li>
<li><strong>Sem dados em pelo menos 5 áreas — uma delas econômica — não há nota.</strong> Preferimos não dar nota a
dar uma nota errada. Um país que não publica inflação, contas do Estado nem dados do setor externo fica sem nota,
mesmo que haja muitos dados sociais e políticos.</li>
<li><strong>Sem liberdades ou sem justiça, não há “Forte”.</strong> Se a área “Liberdades e direitos” tiver nota
abaixo de 25 (regimes sem eleições livres nem imprensa livre), ou a área “Governança e justiça” abaixo de 35 (governo, leis e controle da corrupção entre os ~40% piores do mundo), o país
não passa de Moderado, por mais rico que seja.</li>
<li><strong>Poucos dados não dão “Forte”.</strong> Se só houver dados para menos de 65% do que o método avalia,
o país não passa de Moderado: sem ver as áreas que faltam (bancos, dívida externa, emprego…) não se pode concluir que
é sólido. Além disso, uma área com menos de metade dos seus dados é puxada para 50, em proporção ao que falta — mas
só para baixo: uma área má com poucos dados nunca melhora. Estes países aparecem com a etiqueta “dados limitados”.</li>
<li><strong>Qualidade das estatísticas.</strong> A capacidade do Estado inclui a nota do Banco Mundial à qualidade
do sistema estatístico do país (0 a 100): se os números oficiais são publicados, completos e comparáveis. Um país que
mede mal o que faz é mais difícil de governar — e de avaliar.</li>
<li><strong>Fonte de recurso para os juros da dívida.</strong> Quando o FMI não tem o peso dos juros na receita do
Estado, usamos o do governo central publicado pelo Banco Mundial, marcado como “substituição”.</li>
<li><strong>Pressão sobre a moeda.</strong> Medimos se a moeda está caindo e as reservas a esvaziar mais do que é
normal no próprio país. Acima de 2 desvios do normal, é um alerta grave.</li>
<li><strong>Dívida em moeda estrangeira pesa mais.</strong> Quando mais de 60% da dívida do Estado é externa
(quase sempre em dólares ou euros), o nível seguro de dívida desce para 25% do PIB e o preocupante para 50%:
uma desvalorização faz a dívida crescer de um dia para o outro. Não se aplica a quem emite moeda de reserva nem a
quem não tem moeda própria.</li>
<li><strong>As uniões monetárias africanas têm o seu próprio limite.</strong> Na UEMOA e na CEMAC (franco CFA), o
limite de dívida preocupante é 70% do PIB, o critério de convergência das próprias uniões.</li>
<li><strong>Quem deixou de pagar não é premiado.</strong> Um país em default paga pouco da dívida porque
deixou de pagar, não porque deva pouco. Enquanto o calote durar, o pagamento da dívida externa fica com a nota
mínima.</li>
<li><strong>Alerta de risco bancário.</strong> Quando o crédito cresce mais de 10 pontos do PIB acima da sua
tendência (o limite usado pelos bancos centrais), mostramos um alerta. Não muda a classe, mas entre 2005 e 2014,
com este alerta, houve crise bancária nos 3 anos seguintes em 19% dos casos, contra 3% sem ele. Há um segundo
alerta para quando o crédito sobe mais de 20 pontos do PIB em 5 anos, que identifica países onde a tendência não se
consegue calcular: 18% de crises bancárias nos 3 anos seguintes, contra 4% sem ele.</li>
<li><strong>Depender do petróleo é um risco.</strong> Quando petróleo e gás pesam mais de 20% das exportações, a
nota das relações com o exterior desce; acima de 60%, esse indicador vale zero.</li>
<li><strong>Crédito a mais também conta como risco.</strong> Crédito a famílias e empresas até 100% do PIB é sinal
de um sistema financeiro desenvolvido; muito acima disso, é endividamento excessivo.</li>
<li><strong>Desemprego baixo não chega.</strong> Onde muita gente trabalha por conta própria ou sem contrato, o
desemprego oficial é enganador — por isso também medimos o emprego precário.</li>
<li><strong>Saúde, escola e casa, não só dinheiro.</strong> As condições de vida incluem também as crianças
vacinadas contra o sarampo, os médicos por habitante e quantas crianças concluem os anos iniciais do ensino fundamental; as
infraestruturas incluem as casas que cozinham com gás ou eletricidade em vez de lenha ou carvão.</li>
<li><strong>Meio da tabela vale meio da escala.</strong> Os indicadores de governança do Banco Mundial dizem em que
posição o país está entre todos os países do mundo. Um país exatamente no meio da tabela tem 50 em 100; só os 10%
piores ficam com zero e os 10% melhores com 100. No Índice de Percepção da Corrupção, 15 vale zero e 75 vale 100.</li>
<li><strong>Emprego informal, refugiados e igualdade na lei.</strong> O emprego conta a parte dos trabalhadores
sem contrato nem proteção social (OIT; onde falta, o emprego por conta própria ou familiar). A capacidade do Estado
conta quantas pessoas fugiram do país como refugiadas (ACNUR). A igualdade de gênero inclui o que a lei permite às
mulheres — trabalhar, receber o mesmo salário, herdar, abrir uma empresa (Banco Mundial).</li>
<li><strong>Duas leituras da mesma nota.</strong> Cada ficha mostra também a média das áreas 1 a 4 (“economia e
finanças”) e das áreas 5 a 9 (“sociedade e instituições”), com os mesmos pesos. Um país pode ter contas em ordem e
pobreza alta, ou boas condições de vida e dívida a mais — as duas leituras mostram isso. Não mudam a nota nem a classe.</li>
<li><strong>Rumo nos últimos 10 anos.</strong> Cada ficha diz se a nota está melhorando, estável ou piorando, pela
linha que melhor passa pelas notas dos últimos 10 anos (estável entre −3 e +3 pontos por década; “rápido” a partir
de ±8). Se os dois últimos anos forem no sentido contrário, com 5 pontos ou mais, a etiqueta indica isso (“piorando, mas recuperando”). É só uma descrição: não muda a nota nem a classe. Em “Explorar” pode filtrar os países pelo rumo.</li>
<li><strong>Dados de contexto.</strong> As fichas mostram, sem entrarem na nota, outros dados úteis para ler o país:
produtividade do trabalho (OIT), resultados dos alunos em testes internacionais e índice de capital humano (Banco
Mundial), entre outros. A pobreza multidimensional já conta na nota (área das condições de vida).</li>
</ul>
<h2 id="revisao">Como revemos os dados</h2>
<p>As fontes oficiais também erram: quebras de série, projeções apresentadas como dados medidos e bases que só
são atualizadas um ano depois. Por isso:</p>
<ul>
<li><strong>Validação automática.</strong> Antes de cada publicação, um programa procura valores impossíveis, saltos
bruscos de um ano para o outro e fontes que se contradizem. Se aparecer um problema novo, o site não é atualizado
até alguém revisar.</li>
<li><strong>Correções à mão, sempre assinaladas.</strong> Quando um dado está comprovadamente errado, apagamo-lo ou
nós o corrigimos, e a página do país diz o que mudou e por quê. Dados oficiais duvidosos, sem alternativa confiável, ficam
com um aviso.</li>
<li><strong>Projeções valem menos.</strong> A população, a fecundidade, a expectativa de vida e a migração dos anos
mais recentes são projeções da ONU, não medições, e contam como dados estimados.</li>
<li><strong>Calotes revisados.</strong> A base de calotes de dívida descreve o ano anterior. Os casos
já resolvidos são corrigidos à mão; os restantes aparecem como “por confirmar”.</li>
<li><strong>Conflitos no site certo.</strong> Um país que combate fora do seu território (por exemplo, numa
coligação) não fica com “conflito no país”.</li>
</ul>
<h2 id="margem">A margem da nota</h2>
<p>Alguns valores não são medições: são projeções ou indicadores parecidos usados em vez do que falta. Para ver
quanto isso pesa, recalculamos a nota 500 vezes, mudando esses valores ao acaso dentro do seu erro provável. A ficha
de cada país mostra o intervalo onde caem 90% dessas notas (“provavelmente entre…”) e, quando a classe não é
segura, a probabilidade de o país estar nela. A margem não inclui os indicadores que faltam por completo — esses
contam na porcentagem de dados disponíveis.</p>
<h2 id="risco-bancario">Risco de crise bancária (à parte da nota)</h2>
<p>A nota antecipa bem os calotes de dívida (deixar de pagar) e as crises de moeda (desvalorizações fortes), mas não as crises bancárias: estas acontecem sobretudo em
países ricos, com notas altas, quando o crédito cresce rápido demais (como em 2008). Por isso cada ficha mostra
também um <strong>risco de crise bancária</strong>, que não conta para a nota. É a média de cinco sinais, cada um de
0 (seguro) a 100 (risco):</p>
<ul>
<li>crédito acima da sua tendência (0 a 10 pontos do PIB);</li>
<li>subida do crédito em 5 anos (5 a 20 pontos do PIB);</li>
<li>crédito a famílias e empresas (60% a 120% do PIB);</li>
<li>dívida das famílias (40% a 80% do PIB);</li>
<li>capital dos bancos (12% a 6% dos ativos; quanto menos, mais risco).</li>
</ul>
<p>Risco baixo abaixo de 25, médio de 25 a 50, alto a partir de 50. São precisos pelo menos dois sinais com dados
dos últimos 3 anos. Entre 2005 e 2014, cerca de 16 em cada 100 países com risco alto tiveram uma crise bancária nos
3 anos seguintes, contra 2 em cada 100 com risco baixo. O índice separa bem os países também quando só se olha para
os ricos, por isso não mede só a riqueza. Limite: quase todas as crises da amostra são as de 2007–2009.</p>
<h2>O que mudou e dados abertos</h2>
<p>A página <a href="mudou.html">O que mudou</a> lista os países que mudaram de classe desde a atualização anterior
e de um ano para o outro, com as razões. Todos os resultados e indicadores podem ser
<a href="explorar.html#descargas">baixados em CSV</a>. As fichas mostram também “outros dados” de contexto
(população, impostos, despesa em saúde e educação, despesa militar, emissões…), que não contam para a nota.</p>
<h2>Limites</h2>
<p>Os resultados são automáticos. Alguns indicadores do método completo (por exemplo, liberdade religiosa,
a avaliação das finanças públicas PEFA ou a análise de risco de dívida do FMI) ainda não estão incluídos. A nota não é uma previsão nem um conselho de
investimento.</p>
<h2>Documentação completa</h2>
<ul>
<li><a href="metodo/tecnico.html">Documento técnico v{versao}</a> — todos os indicadores, pesos, escalas, fontes e
alertas da versão em uso, gerado a partir da configuração que calcula as notas, com um exemplo de cálculo passo a passo
e o histórico das versões.</li>
<li><a href="validacao.html">O método é confiável?</a> — o teste com os dados de 2005 a 2021, e
<a href="sensibilidade.html">o que muda com outros pesos</a>.</li>
</ul>
<p class="menor">Histórico: <a href="metodo/Sistema_de_Analise_de_Pais_v{versao_doc}.html">documento original do método
(v{versao_doc})</a> (<a href="metodo/Sistema_de_Analise_de_Pais_v{versao_doc}.pdf">PDF</a>), com a fundamentação de
cada escolha. Não é a versão em uso: o que mudou desde então está no histórico do documento técnico.</p>
</section>
"""
    return pagina(f"Como funciona — {NOME_SITE}", corpo, ativo="metodo")


def _taxas(painel: pathlib.Path, alvo="qualquer"):
    with open(painel, encoding="utf-8") as f:
        ls = [l for l in csv.DictReader(f) if l[alvo] in ("0", "1")]
    out = []
    for c in CLASSES:
        sub = [l for l in ls if l["classe"] == c]
        k = sum(l[alvo] == "1" for l in sub)
        out.append((c, 100 * k / len(sub) if sub else 0, k, len(sub)))
    return out


def grafico_taxas(taxas) -> str:
    mx = max(t[1] for t in taxas) or 1
    linhas = "".join(
        f'<div class="hbar" title="{c}: {_n(p)}% ({k} de {n} casos)"><div class="hbar-rot">{selo(c)}</div>'
        f'<div class="hbar-trilho"><i class="m{CLASSES.index(c)}b" style="width:{100 * p / mx:.1f}%"></i></div>'
        f'<div class="hbar-val">{_n(p, 0)} em 100</div></div>' for c, p, k, n in taxas)
    desc = "; ".join(f"{c}: {_n(p, 0)} em cada 100" for c, p, _, _ in taxas)
    return f'<div class="hbars" role="img" aria-label="{desc}">{linhas}</div>'


def renda_html(cmp: dict) -> str:
    """Seção “A nota sabe mais do que a renda?” (backtest.comparar_com_renda)."""
    q = cmp.get("qualquer")
    if not q:
        return ""
    nomes = {"default": "Calote da dívida", "cambial": "Forte desvalorização da moeda", "qualquer": "Um dos dois"}
    linhas = "".join(
        f"<tr><th scope='row'>{nomes[k]}</th><td class='num'><strong>{_n(v['auc_nota'], 2)}</strong></td>"
        f"<td class='num'>{_n(v['auc_pib'], 2)}</td>"
        + (f"<td class='num'>+{_n(v['ic_diferenca'][0], 2)} a +{_n(v['ic_diferenca'][1], 2)}</td>"
           if v.get("ic_diferenca") and v["ic_diferenca"][0] > 0 else
           f"<td class='num'>{_n(v['ic_diferenca'][0], 2)} a {_n(v['ic_diferenca'][1], 2)}</td>" if v.get("ic_diferenca")
           else "<td class='num'>—</td>") + "</tr>"
        for k, v in cmp.items())
    a0, a1 = q["anos"]
    return f"""<h2>A nota sabe mais do que a renda do país?</h2>
<p>Uma dúvida natural: a nota não seria só uma forma complicada de dizer quem é rico? Para testar, comparamos a nota com
uma referência simples — o <strong>PIB per capita</strong> (em paridade de poder de compra, Banco Mundial) — nos
<strong>mesmos países e anos</strong> ({_n(q['obs'], 0)} país-anos de {a0} a {a1}, {_n(q['crises'], 0)} com crise de
dívida ou de moeda nos 3 anos seguintes).</p>
<p>A medida é a capacidade de separar os países que tiveram crise dos que não tiveram: 0,50 é o acaso, 1,00 seria
acertar sempre (em inglês, <em>AUC</em>). Não é uma correlação.</p>
<div class="tabela"><table class="cmp"><thead><tr><th>Crise nos 3 anos seguintes</th><th class="num">Nota do método</th>
<th class="num">Só o PIB per capita</th><th class="num">Vantagem da nota (IC 95%)</th></tr></thead><tbody>{linhas}
</tbody></table></div>
<p class="menor">O intervalo da vantagem foi calculado sorteando países inteiros (com todos os seus anos), porque os anos
seguidos de um mesmo país não são independentes. Leitura honesta: a nota separa melhor do que a renda sozinha, e a
diferença não se explica pelo acaso; mas é o mesmo período em que o método foi afinado, e isso não prova que cada
indicador da nota seja necessário.</p>"""


def pagina_validacao(raiz, taxas, versao: str | None = None) -> str:
    pasta = raiz / "resultados" / "backtest"

    def rotulo(nome):
        if nome == f"v{versao}":
            return " (versão em uso)"
        return " (rascunho, não publicado)" if "rascunho" in nome else ""
    versoes = [v for v in sorted(pasta.iterdir(), key=lambda v: v.name)
               if (v / "backtest.md").exists() and "-pesos-" not in v.name] if pasta.exists() else []
    atual = [v for v in versoes if v.name == f"v{versao}"]
    antigas = [f'<li><a href="backtest/{v.name}.html">Método {v.name}</a>{rotulo(v.name)}</li>'
               for v in reversed(versoes) if v.name != f"v{versao}"]
    rel = [f'<li><a href="backtest/{v.name}.html">Relatório técnico — método {v.name}</a> (versão em uso)</li>'
           for v in atual]
    rel.append('<li><a href="sensibilidade.html">E se os pesos fossem outros?</a> — o ranking de 2025 e '
               'a previsão de crises com quatro esquemas de pesos alternativos.</li>')
    if (raiz / "docs" / "auditoria_3_paises.md").exists():
        rel.append('<li><a href="metodo/auditoria.html">Auditoria de três países</a> — Brasil, Noruega e Malaui, indicador '
                   'por indicador: o que está certo, o que enganava e o que fica para a próxima versão.</li>')
    historico = (f'<details class="tecnico"><summary>Relatórios das versões anteriores ({len(antigas)})</summary>'
                 '<p class="menor">Guardados para consulta. Os resultados do site vêm só da versão em uso.</p>'
                 f'<ul>{"".join(antigas)}</ul></details>' if antigas else "")
    grafico = grafico_taxas(taxas) if taxas else ""
    conclusao = ""
    if taxas:
        ps = [p for _, p, _, n in taxas if n]
        sobe = all(a < b for a, b in zip(ps, ps[1:]))
        conclusao = ("<p>Quanto pior a classe, mais crises — em todos os degraus." if sobe else
                     "<p>De forma geral, quanto pior a classe, mais crises (nem sempre degrau a degrau).")
        if CALIBRACAO.get("vezes_default"):
            conclusao += (f" Os países Frágeis e Críticos tiveram cerca de <strong>{_n(CALIBRACAO['vezes_default'], 0)} "
                          "vezes mais calotes de dívida</strong> do que os Fortes e Moderados.")
        conclusao += "</p>"
    exemplo = ""
    ex, al = CALIBRACAO.get("exemplo_2006") or {}, CALIBRACAO.get("alerta_credito")
    if al and all(ex.get(i, (0, "", False))[2] for i in ("IRL", "ESP")):
        exemplo = (f"<h2>Um exemplo</h2><p>Em 2006, a Irlanda ({ex['IRL'][1]}, nota {_n(ex['IRL'][0], 0)}) e a Espanha "
                   f"({ex['ESP'][1]}, nota {_n(ex['ESP'][0], 0)}) tinham notas altas, mas o crédito tinha crescido muito "
                   "acima do normal. O método assinala hoje estes “booms de crédito” com um alerta — e as crises "
                   "bancárias chegaram em 2008. Quando o alerta estava ligado, houve crise bancária em "
                   f"{_n(al[0], 0)} de cada 100 casos, contra {_n(al[1], 0)} em 100 sem ele. Por isso cada ficha mostra "
                   'também um <a href="metodo.html#risco-bancario">risco de crise bancária</a>, à parte da nota.</p>')
    corpo = f"""
<section class="faixa secao estreito">
<h1>O método é confiável?</h1>
<p class="lead">Uma nota só é útil se medir algo real. Por isso testamos o método com os dados de 2005 a 2021.</p>
<h2>Como testamos</h2>
<p>Calculamos a nota de cada país em cada ano de 2005 a 2021, usando <strong>só dados desse ano ou de anos
anteriores</strong> (nas versões revisadas de hoje — ver os limites abaixo). Depois vimos o que aconteceu nos 3 anos seguintes: o país deixou de pagar a dívida? A moeda caiu a
pique?</p>
<h2>O resultado</h2>
<p>Quantos países de cada classe tiveram uma crise de dívida ou de moeda nos 3 anos seguintes:</p>
{grafico}
{conclusao}
{exemplo}
{renda_html(RENDA_CMP)}
<h2>O que o teste não prova</h2>
<ul>
<li>Usamos os dados corrigidos de hoje, não os que se conheciam na época: o resultado real seria um pouco pior.</li>
<li>O método foi ajustado olhando para estes mesmos anos. Um teste com anos que o método ainda não viu (2022 em
diante) está <a href="metodo/tecnico.html#teste-futuro">definido com antecedência</a> e será publicado qualquer que seja
o resultado.</li>
<li>A nota descreve o estado do país; não diz quando, nem se, uma crise vai acontecer.</li>
</ul>
<h2>Para quem quer os detalhes</h2>
<ul>{"".join(rel)}</ul>
{historico}
</section>
"""
    return pagina(f"O método é confiável? — {NOME_SITE}", corpo, ativo="")


# ---------------------------------------------------------------- histórico

def calcular_historico(raiz: pathlib.Path, anos, config) -> pathlib.Path:
    """Nota e classe de cada país em cada ano (usa o cache de dados do pipeline)."""
    from .__main__ import _carregar, carregar_correcoes, carregar_eventos
    from .montar import calcular_finais, montar_ano
    cfg = carregar_config(config)
    cfg["monte_carlo"]["ativo"] = False
    fontes, paises, brutos = _carregar()
    isos = {p["iso3"] for p in paises}
    finais = calcular_finais(fontes, brutos, isos, carregar_correcoes(raiz))
    eventos = carregar_eventos()
    destino = raiz / "resultados" / "historico.csv"
    with open(destino, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["iso3", "ano", "score", "classe", "vetos"] + [f"bloco_{b}" for b in AREAS])
        for t in anos:
            for meta, entrada in zip(paises, montar_ano(paises, t, finais, fontes, eventos, cfg)):
                r = analisar(entrada, cfg)
                insuf = r["score"] is None or (r["motivo_condicional"] and "dados insuficientes" in r["motivo_condicional"])
                if insuf:
                    w.writerow([meta["iso3"], t, "", "", ""] + [""] * len(AREAS))
                    continue
                cls = (" / ".join(dict.fromkeys(c["final"] for c in r["classificacao"])) if r["classificacao"]
                       else "Indeterminada")
                vetos = "; ".join(v["nome"] for v in r["vetos"]
                                  if v["estado"] == "acionado" and v["categoria"] in ("macro", "existencial"))
                bl = r["central"]["blocos"]
                areas = ["" if bl.get(b, {}).get("ajustado") is None else round(bl[b]["ajustado"], 1) for b in AREAS]
                w.writerow([meta["iso3"], t, arredondar_nota(r["score"]), cls, vetos] + areas)
    return destino


# ---------------------------------------------------------------- geração

def pagina_404() -> str:
    corpo = (f'<section class="faixa secao"><h1>Página não encontrada</h1>'
             f'<p class="lead">O endereço pode ter mudado ou estar escrito errado.</p>'
             f'<p><a class="botao" href="/index.html">Ir para o início</a> '
             f'<a class="botao sec" href="/explorar.html">Procurar um país</a></p></section>')
    return pagina(f"Página não encontrada — {NOME_SITE}", corpo, raiz="/")


def _extras_web(saida: pathlib.Path) -> None:
    """robots.txt, sitemap.xml e 404.html (a Vercel serve o 404.html quando a página não existe)."""
    (saida / "404.html").write_text(pagina_404(), encoding="utf-8")
    (saida / "robots.txt").write_text(f"User-agent: *\nDisallow: /revisao.html\nSitemap: {URL_SITE}/sitemap.xml\n",
                                      encoding="utf-8")
    hoje = dt.date.today().isoformat()
    urls = sorted(str(p.relative_to(saida)) for p in saida.rglob("*.html")
                  if p.name not in ("404.html", "revisao.html"))
    urls.sort(key=lambda u: (u != "index.html", u.count("/"), u))
    corpo = "".join(f"<url><loc>{URL_SITE}/{html.escape(u)}</loc><lastmod>{hoje}</lastmod></url>\n" for u in urls)
    (saida / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                       f"{corpo}</urlset>\n", encoding="utf-8")


def gerar(raiz: pathlib.Path, ano: int | None = None, config: str | None = None) -> pathlib.Path:
    import datetime as _dt
    hoje_d = _dt.date.today()
    MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro",
             "novembro", "dezembro"]
    ATUALIZADO[0] = f"{hoje_d.day} de {MESES[hoje_d.month - 1]} de {hoje_d.year}"
    RAIZ_SITE[0] = raiz
    res = raiz / "resultados"
    anos = sorted(int(p.name) for p in res.iterdir() if p.is_dir() and p.name.isdigit() and (p / "resumo.csv").exists())
    ano = ano or anos[-1]
    linhas, ok, hist = carregar(raiz, ano)
    for l in linhas:
        l["_total"] = len(ok)
    primeiro = (res / str(ano) / "paises" / f"{linhas[0]['iso3']}.md").read_text(encoding="utf-8")
    versao = re.search(r"método v([\w.\-]+)\)", primeiro).group(1)
    VERSAO_SITE[:] = [versao, str(ano)]
    cfg = carregar_config(config or raiz / "config" / f"v{versao}.yaml")
    from .paginas_extra import rotulos_vetos
    ROT_VETOS.clear()
    ROT_VETOS.update(rotulos_vetos(cfg))
    from .__main__ import carregar_fontes
    from .documento import cobertura_maxima
    COBERTURA_MAX[0] = int(cobertura_maxima(cfg, carregar_fontes()))
    # margem provável da nota: só a incerteza dos valores estimados (os dados faltantes ficam faltando, como na nota)
    cfg["monte_carlo"].update({"ativo": True, "simulacoes": 500, "excluidos": "ignorar"})
    med_reg, med_rend = medias(linhas, "regiao_pt"), medias(linhas, "rend_pt")
    p_of = res / "backtest" / f"v{versao}" / "painel.csv"
    if not p_of.exists():
        p_of = res / "backtest" / "v6.7" / "painel.csv"
    taxas = _taxas(p_of) if p_of.exists() else None

    saida = raiz / "site"
    if saida.exists():
        shutil.rmtree(saida)
    for d in ("paises", "backtest", "metodo"):
        (saida / d).mkdir(parents=True)
    estaticos = pathlib.Path(__file__).parent / "site_estatico"
    if (raiz / "dados" / "bandeiras").exists():
        shutil.copytree(raiz / "dados" / "bandeiras", saida / "bandeiras", dirs_exist_ok=True)
    for f in estaticos.iterdir():
        shutil.copy(f, saida / f.name)
    (saida / "index.html").write_text(pagina_inicio(raiz, linhas, ok, ano, taxas), encoding="utf-8")
    from . import paginas_extra as px
    from .__main__ import carregar_eventos
    from .validar import atrasos_por_decidir, eventos_por_confirmar, fontes_desatualizadas

    (saida / "comparar.html").write_text(pagina_comparar(linhas), encoding="utf-8")
    docs = sorted((raiz / "docs").glob("Sistema_de_Analise_de_Pais_v*.pdf"))
    versao_doc = re.search(r"_v([\d.]+)\.pdf$", docs[-1].name).group(1) if docs else versao
    CALIBRACAO.clear()
    RENDA_CMP.clear()
    if p_of.exists():
        CALIBRACAO.update(calibracao(p_of))
        pib = raiz / "cache" / "wb__NY.GDP.PCAP.PP.CD.json"
        if pib.exists():
            from .backtest import comparar_com_renda
            import json as _json
            RENDA_CMP.update(comparar_com_renda(p_of, _json.loads(pib.read_text(encoding="utf-8"))))
    (saida / "validacao.html").write_text(pagina_validacao(raiz, taxas, versao), encoding="utf-8")
    auto = raiz / "dados" / "auto" / str(ano)
    entradas = {l["iso3"]: yaml.safe_load((auto / f"{l['iso3']}.yaml").read_text(encoding="utf-8")) for l in linhas}
    IMPUT_PIOR[0] = sum(any(isinstance(e, dict) and e.get("proprio_pior") for e in (ent.get("dados") or {}).values())
                        for ent in entradas.values())
    (saida / "metodo.html").write_text(pagina_metodo(cfg, versao, versao_doc), encoding="utf-8")
    med_outros = medianas_outros(linhas, entradas)
    from .risco_bancario import calcular as risco_bancario
    for l in linhas:
        l["rb"] = risco_bancario(entradas[l["iso3"]].get("dados") or {}, ano)
    margens = {}
    oscs = sorted(o for h in hist.values() if (o := oscilacao(h, ano)) is not None)
    if oscs:
        OSCILACAO_GERAL[0] = oscs[len(oscs) // 2]
    exemplo = None
    for l in linhas:
        md = (res / str(ano) / "paises" / f"{l['iso3']}.md").read_text(encoding="utf-8")
        entrada = entradas[l["iso3"]]
        r = analisar(entrada, cfg)
        if l["classificado"]:
            l["leit"] = leituras(r)
            l["rumo"] = rumo(hist.get(l["iso3"], []), int(r["ano_referencia"]))
        if l["iso3"] == "BRA" and l["classificado"]:
            exemplo = (r, l["nome_pt"])
        if l["classificado"] and r.get("monte_carlo"):
            margens[l["iso3"]] = (r["monte_carlo"]["p05"], r["monte_carlo"]["p95"])
        (saida / "paises" / f"{l['iso3']}.html").write_text(
            pagina_pais(l, r, md, hist.get(l["iso3"], []), med_reg.get(l["regiao_pt"], {}),
                        med_rend.get(l["rend_pt"], {}), regime_de(entrada), entrada,
                        med_outros.get(l["regiao_pt"])), encoding="utf-8")
    links = px.escrever_csvs(saida, linhas, hist, entradas, margens, ano)
    (saida / "explorar.html").write_text(pagina_explorar(linhas, ano, px.secao_descargas(links, ano)), encoding="utf-8")
    nomes = {l["iso3"]: l["nome_pt"] for l in linhas}
    from . import sensibilidade as sens
    cfg_sens = carregar_config(config or raiz / "config" / f"v{versao}.yaml")
    (saida / "sensibilidade.html").write_text(
        sens.pagina(cfg_sens, sens.resultados_2025(entradas, cfg_sens, analisar), nomes, res / "backtest", pagina, NOME_SITE),
        encoding="utf-8")
    anterior = res / str(ano) / "resumo_anterior.csv"
    meta = (yaml.safe_load((res / str(ano) / "resumo_anterior.yaml").read_text(encoding="utf-8"))
            if (res / str(ano) / "resumo_anterior.yaml").exists() else None)
    rot = px.rotulos_vetos(cfg)
    ms_atual = (px.mudancas(px.ler_resumo(anterior), px.ler_resumo(res / str(ano) / "resumo.csv"), rot)
                if meta else [])
    (saida / "mudou.html").write_text(px.pagina_mudou(ms_atual, meta, px.mudancas_ano(res / "historico.csv", ano, rot),
                                                      ano, nomes),
                                      encoding="utf-8")
    eventos = carregar_eventos()
    hoje = dt.date.today().year
    filas = [(a, eventos_por_confirmar(eventos, a) + atrasos_por_decidir(eventos, a), fontes_desatualizadas(eventos, a))
             for a in range(ano, min(ano + 1, hoje) + 1)]
    (saida / "revisao.html").write_text(px.pagina_revisao(filas, nomes), encoding="utf-8")
    bt = res / "backtest"
    if bt.exists():
        for v in sorted(bt.iterdir()):
            if (v / "backtest.md").exists():
                corpo = (f'<section class="faixa secao"><p class="migalhas"><a href="../validacao.html">← O método é confiável?</a></p>'
                         f'<article class="relatorio">{md_para_html((v / "backtest.md").read_text(encoding="utf-8"))}</article></section>')
                (saida / "backtest" / f"{v.name}.html").write_text(
                    pagina(f"Relatório técnico do backtest — {v.name}", corpo, raiz="../"), encoding="utf-8")
    for f in (raiz / "docs").glob("Sistema_de_Analise_de_Pais_v*.*"):
        if f.suffix in (".html", ".pdf"):
            shutil.copy(f, saida / "metodo" / f.name)
    from .__main__ import carregar_fontes
    from .documento import pagina_tecnico
    (saida / "metodo" / "tecnico.html").write_text(
        pagina_tecnico(raiz, saida / "metodo", cfg, carregar_fontes(), versao, exemplo, ano), encoding="utf-8")
    if (raiz / "docs" / "estilo.css").exists():
        shutil.copy(raiz / "docs" / "estilo.css", saida / "metodo" / "estilo.css")
    aud = raiz / "docs" / "auditoria_3_paises.md"
    if aud.exists():
        h = md_para_html(aud.read_text(encoding="utf-8")).replace('href="teste_futuro.md"', 'href="tecnico.html#teste-futuro"')
        (saida / "metodo" / "auditoria.html").write_text(pagina(
            f"Auditoria: Brasil, Noruega e Malaui — {NOME_SITE}",
            f'<section class="faixa secao"><p class="migalhas"><a href="../validacao.html">← O método é confiável?</a></p>'
            f'<article class="relatorio">{h}</article></section>', raiz="../"), encoding="utf-8")
    _extras_web(saida)
    (saida / "gerado.txt").write_text(f"ano {ano} · método v{versao} · gerado em {dt.date.today().isoformat()}\n",
                                      encoding="utf-8")
    return saida
