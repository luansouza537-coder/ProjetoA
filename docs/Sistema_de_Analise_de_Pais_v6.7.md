---
title: "Sistema de Análise de País — v6.7"
lang: pt-PT
---

# Sistema de Análise de País — v6.7

Documento único. É a v6.6 com três correções encontradas ao testar o motor e a definição da dependência de idosos (Secção 11.1). A v6.6 já integrava as correções da auditoria à v6.5 que **não dependem de decisões de desenho do construto** (Secção 11.2). A v6.7 tem um **motor de cálculo em código** (`motor/`) e uma configuração versionada (`config/v6.7.yaml`) que contém todas as regras numéricas deste documento. O chat deixa de fazer as contas: recolhe e valida os dados, corre o motor (ou confere-o) e escreve o parecer. As decisões estruturais ficam num rascunho da v7 (`config/v7-rascunho.yaml`, Secção 9), que se liga e desliga por configuração.

## 0. Declaração de propósito

O score composto mede **robustez estrutural**: a capacidade do país de absorver choques sem rutura institucional, económica ou social. Não mede prosperidade, felicidade, qualidade de vida ou justiça social. A classe «Intermédio» (40–54) reconhece países em transição. Nota: alguns indicadores dos Blocos E, F2 e H são normativos. A proposta da v7 é separá-los num índice próprio (Secção 9.1).

## 1. Arquitetura

| Elemento | Quem faz | O que faz |
|---|---|---|
| Motor (`python -m motor`) | Código | Interpolação, agregação, fit share, vetos, classificação, extremos, relatório |
| Analista (Claude) | Executa no chat | Extração e tipificação dos dados, ficheiro de entrada, verificação, parecer |
| Utilizador | Valida | Confirma o perfil e o peer group, revê os dados, aprova o parecer |

Regra de ouro: cada passo é mostrado; o utilizador pode interromper, corrigir ou pedir recálculo a qualquer momento. Sem acesso ao motor, o analista aplica as mesmas regras à mão e declara «cálculo manual».

**Níveis.** **Tier 1** = filtros (perfil de país, peer group e vetos: Passos 1 e 5). **Tier 2** = score (9 blocos: Secção 3). **Tier 3** = módulos qualitativos (Secção 7), sem efeito no score. Todo o resultado indica a **versão do método** (v6.7).

## 2. Protocolo de execução — 7 passos

### Passo 1 — Contexto, perfil e peer group

- Identificar país, região, nível de rendimento (Banco Mundial), regime cambial e acesso a mercado (FMI).
- Declarar o **perfil de aplicabilidade** (tabela abaixo) e o **grupo de dívida** (avançada, emergente, fronteira ou FX).
- Declarar o **acesso a mercado** (classificação do FMI). Com acesso a mercado, o DSA de baixo rendimento (Bloco C) é Não aplicável.
- Peer group (opcional): (1) PIB per capita PPP ±30%; (2) mesma região; (3) mesmo regime cambial; (4) mesmo acesso a mercado; (5) excluir países com 2+ vetos ativos; (6) mínimo 4 países. Fallback: ±40%; depois global; depois «país isolado». **Na v6.7 o peer group só serve para o limiar do veto de dívida (P75); nenhum score depende dele.** Sem peer group, usam-se os thresholds fixos e declara-se isso.

**Perfis de aplicabilidade (provisórios):**

| Perfil | Critério | Indicadores e vetos «Não aplicável» |
|---|---|---|
| P1 Emissor de moeda de reserva ou economia avançada com câmbio flutuante | Emite USD, EUR, GBP, JPY ou CNY; ou câmbio flutuante com dívida soberana sobretudo em moeda local e rating ≥ AA− | Reservas em meses e veto de reservas; EMP e veto de EMP; serviço da dívida/exportações e o seu veto; dívida externa bruta (usar a líquida) |
| P2 Membro de união monetária ou economia dolarizada | Sem política monetária própria | REER, juros reais, EMP e veto de EMP; reservas em meses e veto de reservas (usar as da união, se existirem) |
| P3 Centro financeiro ou PIB distorcido por multinacionais | Dívida externa bruta muito acima do PIB por causa do setor financeiro ou de dívida intercompany | Dívida externa bruta (usar a líquida); PIB per capita (usar RNB per capita) |
| P4 Padrão | Os restantes (emergentes e fronteira) | Nenhum |

Um país pode ter dois perfis (por exemplo P1 e P3); aplicam-se as isenções de ambos.

**Grupo de dívida:** P1 → avançada; rendimento alto ou médio-alto → emergente; restantes → fronteira. Dívida predominantemente em moeda estrangeira → FX, qualquer que seja o grupo.

### Passo 2 — Extração de dados (com fontes e tipo)

Cada valor leva fonte, ano, URL e data de acesso, e um **tipo**. A penalização no fit share é **proporcional ao peso global** do indicador:

| Tipo | Definição | Penalização no fit share |
|---|---|---|
| Observado | Valor numérico realizado, dentro da janela de idade, de fonte primária ou de agregador que cita a primária | 0 |
| Derivado por método | Índice ou fórmula que o próprio sistema define, com entradas observadas: juros reais, reservas em meses, Basic Balance, médias de sub-scores (infraestrutura, digitalização, governança, capacidade de implementação) | 0 |
| Derivado por substituição | Falta o dado direto e é reconstruído a partir de outros (ex.: saldo global em vez de primário; HHI por limite inferior; produtividade calculada à mão) | 25% do peso global |
| Projeção | Valor projetado (WEO, orçamento, ano corrente ou seguinte) | 50% do peso global |
| Triangulado | Duas fontes do mesmo tipo com dispersão >20%: usar a mediana | 50% do peso global |
| Não aplicável | O perfil isenta o indicador, a definição está pendente, ou é opcional sem dados | Sai do denominador; sem penalização |
| Excluído | Sem fonte, sem ano, valor só qualitativo, fora da janela de idade, incoerente, ou sem threshold definido | 100% do peso global |

Um derivado por método herda o pior tipo das suas entradas (ex.: juros reais com inflação projetada = Projeção).

**Janela de idade (por ciclo de publicação):**

| Classe | Janela | Exemplos |
|---|---|---|
| Macro anual/mensal | 2 anos | PIB, inflação, reservas, dívida, desemprego |
| Índice anual com desfasamento | 3 anos | WGI, GRI, SPAR, IDH-D, RSF, ITUC, mortalidade infantil |
| Inquérito | 5 anos | Gini, informalidade, pobreza, NEET, OOP, LAYS, casamento infantil |
| Avaliação periódica | 6 anos, marcada «antigo» acima de 3 | PEFA, SIGI, EGDI, emigração de qualificados (DIOC), execução do investimento |

A idade conta-se em anos entre o ano do dado e o ano de referência, e o ano do inquérito fica visível. A classe de cada indicador está na configuração.

Regras: o realizado tem preferência sobre a projeção. Valor assumido é proibido. Rácios com PIB nominal usam numerador e denominador do mesmo ano e da mesma série; quebras de série são declaradas. **Coerência:** um valor agregado tem de ficar entre os valores dos seus subgrupos (por exemplo, a mortalidade infantil total entre a masculina e a feminina); se não ficar, o valor é Excluído. Dados de agregadores inconsistentes com a fonte primária são marcados ⚠ e, se não confirmados, Excluídos. **Definições fixadas:** o saldo fiscal é o primário do governo geral (o global entra como Derivado por substituição); as reservas são brutas. Sem ferramenta de busca, os dados vêm do conhecimento do analista com data declarada e a verificação fica pendente.

### Passo 3 — Folha de cálculo por bloco

Para cada bloco (A, B, C, D, E, F1, F2, G, H):

| Indicador | Valor (tipo) | Ano | Score individual | Peso interno | Fonte |
|---|---|---|---|---|---|

O motor gera esta folha. **Ordem única de cálculo (pipeline)**, aplicada igual ao score central, aos extremos e às simulações:

> (1) interpolação → (2) média ponderada do bloco com pesos renormalizados → (3) racionamento de divisas −20 no Bloco B → (4) multiplicador de trajetória → (5) truncamento 0–100 → (6) composto ponderado pela cobertura → (7) contágio −5 → (8) classe base → (9) teto por bloco crítico (só v7) → (10) escada de vetos

Cada bloco mostra a **cobertura interna** = Σ pesos internos dos indicadores com dados / Σ pesos internos dos indicadores **aplicáveis** (de 0 a 1). Os Não aplicáveis saem dos dois lados. Abaixo de 50% o bloco fica marcado ⚠ **Parcial**. **Indicadores categóricos** (🟢/🟡/🔴): 100, 50 e 0, salvo escala própria declarada (DSA, PEFA).

### Passo 4 — Trajetória e contágio

- **Trajetória (definição provisória).** Para cada indicador observado com valor de há 5 anos, calcular a variação do score individual. Os indicadores que estão nos 100 nos dois anos **saem da média** (não podem subir; evita o viés de teto). São precisas **pelo menos 3 variações válidas**; com menos, ×1,00, declarado (evita que um só indicador decida o bloco). A trajetória do bloco é a média das variações restantes: acima de +5 pontos = melhorando (×1,05); abaixo de −5 = deteriorando (×0,95); caso contrário estável (×1,00). Exige série de 5 anos em pelo menos 50% dos indicadores aplicáveis do bloco; senão ×1,00, declarado.
- Contágio regional: ver 4.5. Se ICR > 0,75 → −5 pontos no score composto.

### Passo 5 — Vetos

| Indicador | Valor | Limiar | Categoria | Acionado? | Alerta? |
|---|---|---|---|---|---|
| Dívida/PIB (nível e variação 5 anos) | | ver 5.1 | Macro | | |
| Reservas (meses) | | < 2 | Macro | | |
| Inflação | | > 25% ou deflação persistente com recessão | Macro | | |
| EMP | | > 2 dp | Macro | | |
| Serviço da dívida/exportações | | > 40% | Macro | | |
| Conflito armado | | ver 5.1 | Existencial | | |
| Default / debt distress | | ver 5.1 | Existencial | | |

Estados possíveis: **Sim**, **Não**, **Não aplicável** (pelo perfil) e **Não verificável** (sem dado ou tendência; não conta como veto e é declarado). Alerta = |valor − limiar| / limiar ≤ 0,10, ou alerta qualitativo declarado (ex.: DSA com risco «alto»); o alerta não altera a classe. **Eventos por declarar:** conflito armado e default são declarados em todas as análises, mesmo quando a resposta é «nenhum». Um veto existencial por declarar torna a classificação «Indeterminada — eventos de veto por declarar» até ser declarado; um veto macro por declarar gera um aviso no topo do relatório. Com conflito armado ativo, aplicar o teste de funcionalidade do Estado (5.2).

### Passo 6 — Fit share, cobertura e classificação

Calcular fit share e incerteza (4.6), verificar a cobertura mínima (4.7), classificação base (4.8), regra de veto (4.9) e limites extremos e confiança (4.10).

### Passo 7 — Parecer

Diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos. O parecer interpreta, **não altera** os números.

Saída obrigatória: **Método: v6.7 · Classificação: [X] · Score: [Y]/100 · Fit share: [Z]% · Vetos: [N macro + M existencial] · Incerteza: [±W] · Confiança: [Alta, Média ou Baixa]**, seguida da faixa de classe e dos limites extremos (4.10). Com Estado indeterminado (4.9), a saída tem **duas linhas**, uma por resultado.

## 3. Tier 2 — 9 blocos

**Regra geral de midpoint:** sem midpoint indicado, usa-se o centro da banda amarela. **Renormalização:** se um indicador é Excluído ou Não aplicável, o seu peso interno é redistribuído proporcionalmente pelos restantes da linha e depois do bloco; se um bloco inteiro é Excluído, fica com cobertura 0. Os fallbacks do Bloco E resultam desta regra. **Thresholds provisórios:** os indicadores que na v6.5 não tinham threshold (pobreza monetária e multidimensional, IDH-D, LAYS, salário médio) recebem thresholds provisórios, marcados, a calibrar no backtest. **Indicadores duplos** (ex.: inflação núcleo e expectativas) são a média simples dos dois sub-scores.

### A. Atividade e Transformação Produtiva — 10%

| Indicador | Peso | Threshold | Midpoint |
|---|---|---|---|
| Crescimento do PIB real | 25% | 🟢 >3% · 🟡 1–3% · 🔴 <1% | 2% |
| PIB per capita PPP | 15% | **Escala logarítmica**: 100 × [ln(x) − ln(1.000)] / [ln(75.000) − ln(1.000)], truncado 0–100 | — |
| FBKF (% PIB) | 20% | 🟢 >22% · 🟡 17–22% · 🔴 <17% | 19,5% |
| Produção industrial (var. anual) | 10% | 🟢 >3% · 🟡 0–3% · 🔴 <0% | 1,5% |
| Emprego na agricultura | 15% | 🟢 <10% · 🟡 10–40% · 🔴 >40% | 25% |
| VA da manufatura/PIB | 10% | 🟢 >15% · 🟡 8–15% · 🔴 <8% | 11,5% |
| Vendas no varejo (var. anual real) | 5% | 🟢 >2% · 🟡 0–2% · 🔴 <0% | 1% |

### B. Preços, Moeda e Financeiro — 10%

| Indicador | Peso | Threshold | Midpoint |
|---|---|---|---|
| Inflação IPC | 20% | 🟢 <5% · 🟡 5–10% · 🔴 >10% (veto se >25%) | 7,5% |
| Inflação núcleo e expectativas (média dos dois) | 10% | cada: 🟢 <4% · 🟡 4–8% · 🔴 >8% | 6% |
| Câmbio real efetivo (REER) | 10% | Desvio absoluto vs média de 10 anos: 🟢 ≤10% · 🟡 10–30% · 🔴 >30% | 20% |
| Taxa de juros real ex-post (taxa de política menos inflação; Derivado por método) | 10% | 🟢 0 a +4% · 🟡 −3 a 0% ou +4 a +8% · 🔴 <−3% ou >+8% (escala em U) | −1,5% e +6% |
| Crédito ao setor privado/PIB | 15% | 🟢 >40% · 🟡 20–40% · 🔴 <20% | 30% |
| NPLs | 15% | 🟢 <4% · 🟡 4–8% · 🔴 >8% | 6% |
| EMP | 20% | 🟢 <1 dp · 🟡 1–2 dp · 🔴 >2 dp (veto macro) | 1,5 dp |

Racionamento de divisas (Sim/Não): se Sim, −20 pontos no Bloco B, no passo (3) do pipeline.

### C. Fiscal — 15%

| Indicador | Peso | Threshold | Midpoint |
|---|---|---|---|
| Saldo primário (governo geral) | 22% | 🟢 superávit primário · 🟡 défice 0 a −5% · 🔴 défice >5% | −2,5% |
| Receita/PIB | 20% | 🟢 >25% · 🟡 15–25% · 🔴 <15% | 20% |
| Juros/receita | 13% | 🟢 <10% · 🟡 10–20% · 🔴 >20% | 15% |
| Dívida pública/PIB | 20% | **Por grupo:** avançada 🟢 <60 · 🔴 >90; emergente 🟢 <50 · 🔴 >70; fronteira 🟢 <35 · 🔴 >55; FX 🟢 <25 · 🔴 >50 | centro da banda |
| Risco de debt distress (DSA Banco Mundial–FMI) | 10% | 🟢 baixo = 100 · 🟡 moderado = 50 · 🔴 alto = 15 · em distress = 0 (**escala própria**). DSA com ≤ 2 anos; Não aplicável a países com acesso a mercado; sem DSA válido → Excluído | 50 |
| Regras fiscais e conselhos | 5% | 🟢 regra com correção + conselho · 🟡 regra sem correção · 🔴 sem regra (100, 50, 0) | — |
| Proteção social (% PIB) | 10% | 🟢 >12,9% · 🟡 3,3–12,9% · 🔴 <3,3% | 8,1% |

### D. Setor Externo — 18%

| Indicador | Peso | Threshold | Midpoint |
|---|---|---|---|
| Balança comercial (% PIB) | 7% | 🟢 ≥0% · 🟡 0 a −5% · 🔴 <−5% | −2,5% |
| Conta corrente/PIB | 10% | 🟢 >−2% · 🟡 −2 a −5% · 🔴 <−5% | −3,5% |
| Reservas brutas (meses de importação; Derivado por método = reservas / (importações de bens e serviços do mesmo ano / 12)) | 13% | 🟢 >6 · 🟡 3–6 · 🔴 <3 (veto se <2) | 4,5 |
| Dívida externa/PIB (bruta; líquida nos perfis P1 e P3) | 10% | 🟢 <30% · 🟡 30–50% · 🔴 >50% | 40% |
| Serviço da dívida/exportações | 13% | 🟢 <15% · 🟡 15–25% · 🔴 >25% (veto se >40%) | 20% |
| Basic Balance (CC + IED líquido, % PIB; Derivado por método) | 8% | 🟢 >0 · 🟡 0 a −2% · 🔴 <−2% | −1% |
| Remessas/PIB | 8% | 🟢 <10% · 🟡 10–25% · 🔴 >25% | 17,5% |
| Concentração exportadora (HHI por produto, ano completo; limite inferior = Derivado por substituição) | 8% | 🟢 <0,15 · 🟡 0,15–0,25 · 🔴 >0,25 | 0,20 |
| SSFSSR (**definição pendente**; Não aplicável até o autor confirmar, sem penalização) | 7% | 🟢 ≥100% · 🟡 80–99% · 🔴 <80% | 90% |
| Dependência de importação de cereais | 8% | 🟢 <30% · 🟡 30–60% · 🔴 >60% | 45% |
| Dependência de importação de energia (líquida; exportador líquido = 100) | 8% | 🟢 <20% · 🟡 20–50% · 🔴 >50% | 35% |

### E. Trabalho e Social — 18%

| Linha | Peso | Sub-indicadores (peso interno) |
|---|---|---|
| Desemprego + Informalidade + NEET | 20% | Desemp. 40% · Inf. 40% · NEET 20% |
| Gini + Pobreza + IDH-D | 15% | Gini 40% · Pob. mon. 40% · Pob. multidim. 10% · IDH-D 10% |
| Mortalidade infantil + OOP | 15% | Mort. 60% · OOP 40% |
| Educação (Matrícula + LAYS) | 10% | Matrícula 60% · LAYS 40% |
| Salário Médio + Mínimo (PPP) | 10% | Médio 50% · Mínimo 50% (sem salário mínimo legal: Mínimo Não aplicável) |
| SIGI (género) | 5% | — |
| **IHR SPAR da OMS** (substitui o GHS Index) | 5% | — |
| Taxa de suicídio | 5% | — |
| Casamento infantil | 5% | — |
| ITUC Global Rights Index | 5% | — |
| Cobertura de pensões (opcional) | 5% | — |

Sem pensões, o indicador é Não aplicável (sai do denominador; equivale a dividir por 0,95).

| Indicador | Threshold | Midpoint |
|---|---|---|
| Desemprego | 🟢 <5% · 🟡 5–10% · 🔴 >10% | 7,5% |
| Informalidade | 🟢 <30% · 🟡 30–60% · 🔴 >60% | 45% |
| NEET | 🟢 <10% · 🟡 10–25% · 🔴 >25% | 17,5% |
| Gini | 🟢 <0,35 · 🟡 0,35–0,45 · 🔴 >0,45 | 0,40 |
| Pobreza monetária (linha internacional; **provisório**) | 🟢 <2% · 🟡 2–10% · 🔴 >10% | 6% |
| Pobreza multidimensional (MPI; **provisório**) | 🟢 <5% · 🟡 5–25% · 🔴 >25% | 15% |
| IDH-D (**provisório**) | 🟢 >0,7 · 🟡 0,5–0,7 · 🔴 <0,5 | 0,6 |
| Mortalidade infantil | 🟢 <15 · 🟡 15–40 · 🔴 >40 | 27,5 |
| OOP saúde | 🟢 <20% · 🟡 20–40% · 🔴 >40% | 30% |
| Matrícula superior | 🟢 >50% · 🟡 25–50% · 🔴 <25% | 37,5% |
| LAYS (**provisório**) | 🟢 >10 · 🟡 6–10 · 🔴 <6 | 8 |
| Salário médio PPP mensal (**provisório**) | 🟢 >2.500 · 🟡 1.000–2.500 · 🔴 <1.000 | 1.750 |
| Salário mínimo PPP mensal | 🟢 >400 · 🟡 150–400 · 🔴 <150 | 275 |
| SIGI | 🟢 <20 · 🟡 20–40 · 🔴 >40 | 30 |
| IHR SPAR (**provisório**) | 🟢 >80 · 🟡 60–80 · 🔴 <60 | 70 |
| Taxa de suicídio | 🟢 <10 · 🟡 10–20 · 🔴 >20 | 15 |
| Casamento infantil | 🟢 <10% · 🟡 10–30% · 🔴 >30% | 20% |
| ITUC (1–5+; 5+ conta como 5; o limiar vermelho para a interpolação é 4) | 🟢 1 · 🟡 2–3 · 🔴 4–5+ | 2,5 |
| Cobertura de pensões | 🟢 >70% · 🟡 40–70% · 🔴 <40% | 55% |

Fallbacks dentro da linha (resultam da renormalização): sem NEET → Desemp. 50% · Inf. 50%; sem OOP → Mortalidade 100%; sem LAYS → Matrícula 100%; sem Salário Mínimo → Médio 100%.

### F1. Capacidade Estatal — 7%

| Indicador | Peso | Threshold / método | Midpoint |
|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) | 30% | Média simples de PEFA (A, B+, B = 100 · C+ = 75 · C = 50 · D+ = 25 · D = 0) e GE (>50º = 100 · 37,5º = 50 · <25º = 0). O GE conta só aqui | 50 |
| Execução do investimento de capital | 20% | 🟢 >80% · 🟡 50–80% · 🔴 <50% | 65% |
| Infraestrutura básica | 20% | Média simples de 3 sub-scores: água (🟢 >85% · 🔴 <50%; mid 67,5%), saneamento (🟢 >75% · 🔴 <40%; mid 57,5%), eletricidade (🟢 >95% · 🔴 <75%; mid 85%) | calculado |
| Digitalização | 15% | Média simples de 3 sub-scores: móvel por 100 hab. (🟢 >100 · 🔴 <70; mid 85), internet (🟢 >70% · 🔴 <30%; mid 50%), EGDI (🟢 >0,7 · 🔴 <0,4; mid 0,55) | calculado |
| Produtividade por trabalhador | 15% | 🟢 crescimento >2% · 🟡 0–2% · 🔴 <0% | 1% |

### F2. Qualidade Institucional — 7%

Sem duplicações: o WGI Government Effectiveness está só em F1; o ND-GAIN passa para o Tier 3 (sem peso).

| Indicador | Peso | Threshold | Midpoint |
|---|---|---|---|
| Governança (média dos sub-scores das 4 dimensões WGI: Voice & Accountability, Political Stability, Regulatory Quality e Control of Corruption; o CPI pode substituir o Control of Corruption, convertido em percentil global) | 32% | cada: 🟢 >60º · 🟡 30–60º · 🔴 <30º | 45º |
| Qualidade democrática (Freedom House 0–100; V-Dem convertido × 100) | 31% | 🟢 >80 · 🟡 40–80 · 🔴 <40 | 60 |
| Estado de direito (WGI Rule of Law) | 25% | 🟢 >60º · 🟡 30–60º · 🔴 <30º | 45º |
| Liberdade de imprensa (posição RSF) | 12% | 🟢 top 30 · 🟡 30–100 · 🔴 >100 | 65 |

### G. Demografia e Migração — 10%

| Indicador | Peso | Threshold | Midpoint |
|---|---|---|---|
| TFR (escala em U) | 35% | 🟢 1,8–2,5 · 🟡 1,4–1,8 ou 2,5–3,5 · 🔴 <1,4 ou >3,5 | 1,6 e 3,0 |
| População com 65+ anos (% do total; fixado na v6.7) | 35% | 🟢 <7% · 🟡 7–14% · 🔴 >14% | 10,5% |
| Saldo migratório (% pop./ano) | 15% | 🟢 >−0,5% · 🟡 −0,5 a −2% · 🔴 <−2% | −1,25% |
| Emigração de qualificados | 15% | 🟢 <5% · 🟡 5–15% · 🔴 >15% | 10% |

### H. Liberdade Religiosa — 5%

| Indicador | Peso | Threshold | Midpoint |
|---|---|---|---|
| GRI — Government Restrictions Index | 100% | 🟢 <2 · 🟡 2–5 · 🔴 >5 | 3,5 |

Pesos dos blocos: A 10 + B 10 + C 15 + D 18 + E 18 + F1 7 + F2 7 + G 10 + H 5 = 100%.

## 4. Fórmula de agregação

**4.1 Interpolação.** Limiar verde = 100; midpoint da banda amarela = 50; limiar vermelho = 0; linear entre pontos; dentro da banda verde = 100; para lá do vermelho = 0. Em indicadores em U (juros reais, TFR) interpola-se de cada lado ao respetivo midpoint.

**4.2 Score do bloco.** Média ponderada com pesos internos renormalizados (primeiro dentro da linha, depois no bloco).

**4.3 Score composto ponderado pela cobertura.** Score = Σ (peso do bloco × cobertura interna × score do bloco) / Σ (peso do bloco × cobertura interna), com os scores de bloco já ajustados. Um bloco sem dados tem cobertura 0.

**4.4 Trajetória.** Ver Passo 4.

**4.5 Contágio regional.**

- Documentar 5 parceiros (peso no comércio, EMP em dp, rating).
- **EMP_norm = max(0, min(1, EMP_dp / 4))**: um parceiro com a moeda a apreciar (EMP < 0) conta como 0, não reduz o contágio.
- Rating_norm = nota / 21, com a escala: AAA 21 · AA+ 20 · AA 19 · AA− 18 · A+ 17 · A 16 · A− 15 · BBB+ 14 · BBB 13 · BBB− 12 · BB+ 11 · BB 10 · BB− 9 · B+ 8 · B 7 · B− 6 · CCC+ 5 · CCC 4 · CCC− 3 · CC 2 · C 1 · D/SD 0. Com ratings discordantes, usar a mediana das agências.
- Parceiro sem rating ou sem EMP: excluído; os pesos de comércio dos restantes são renormalizados para somar 1. Com menos de 3 parceiros utilizáveis, ICR = «não calculado», sem penalização, declarado.
- ICR = 0,5 × EMP_norm ponderado + 0,5 × (1 − Rating_norm ponderado). Se ICR > 0,75 → −5 pontos.

**4.6 Fit share e incerteza.**

- Peso global de um indicador = peso do bloco × peso interno original da linha × peso do sub-indicador (antes da renormalização). Indicadores Não aplicáveis saem do denominador.
- **Fit share = 100% × [1 − Σ(peso global × penalização do tipo) / Σ(peso global aplicável)]**, com as penalizações do Passo 2. Sem piso: se o resultado for <20%, aplica-se a Secção 6.

| Fit share | Incerteza base |
|---|---|
| ≥90% | ±0 |
| 70–89% | ±5 |
| 50–69% | ±10 |
| 30–49% | ±15 |
| 20–29% | ±20 |
| <20% | Classificação condicional (Secção 6) |

Se existir pelo menos um indicador Projeção, Triangulado ou Derivado por substituição, soma-se **+5 uma única vez** à incerteza. Os Derivados por método não contam.

**4.7 Cobertura mínima.** É obrigatório ter **cobertura interna ≥ 50% em pelo menos 5 blocos**, incluindo pelo menos um de E, F1 ou F2. Se falhar, aplica-se a Secção 6, qualquer que seja o fit share.

**4.8 Classificação base.** 75–100 Forte · 55–74 Moderado · 40–54 Intermédio · 25–39 Frágil · 0–24 Crítico. Cutoffs provisórios, a calibrar.

**4.9 Regra de veto (escada única).** Ordem das classes: Forte > Moderado > Intermédio > Frágil > Crítico.

| Vetos ativos | Classificação final |
|---|---|
| 0 | Classe base |
| 1 macro | Base −1 classe (piso: Frágil) |
| 1 existencial + Estado funcional | Base −1 classe, com teto Moderado, mais etiqueta «alerta geopolítico» (piso: Frágil) |
| 1 existencial + Estado não funcional | Base −2 classes (piso: Frágil) |
| 1 existencial + Estado indeterminado | Reportar os dois resultados (funcional e não funcional) |
| 2 ou mais (qualquer tipo) | Crítico |
| Base Crítico | Crítico |

O teste de funcionalidade (5.2) só se aplica ao conflito armado. **Um veto existencial sem teste (default / debt distress) segue a linha «Estado funcional».**

**4.10 Limites extremos e confiança (obrigatórios se o fit share <50%; sempre calculados pelo motor).**

- **(a) Limites extremos.** Score mínimo = o pipeline completo com todos os Excluídos a 0; score máximo = o mesmo com todos os Excluídos a 100 (cobertura passa a 1). O multiplicador de trajetória do cenário central mantém-se, por isso o score central fica sempre entre os dois. Informativos; não são cenários.
- **(b) Faixa de classe final.** Aplicar a classificação base (4.8) e a regra de veto (4.9) ao score central, a (score − W) e a (score + W), onde W é a incerteza (4.6). Reportar «Classe central; faixa X a Y».
- **(c) Confiança.** Alta se a faixa cobre 1 classe; Média se cobre 2; Baixa se cobre 3 ou mais. A faixa **não** torna a classificação condicional; a classificação só é condicional nos casos da Secção 6.

## 5. Regra de veto

**5.1 Tipologia.**

| Categoria | Indicadores |
|---|---|
| Existencial | Conflito armado ativo · Default · Debt distress |
| Macroeconómico | Dívida/PIB acima do limiar e crescente · Reservas <2 meses · Inflação >25% ou deflação persistente com recessão · EMP >2 dp · Serviço da dívida/exportações >40% |

- **Dívida «acima do limiar»:** acima do percentil 75 do peer group, se existir; senão, acima do limiar vermelho do grupo de dívida (avançada 90%, emergente 70%, fronteira 55%, FX 50%). **«Crescente»:** +3 p.p. do PIB em 5 anos. Se a tendência não for verificável, o veto é «Não verificável» (não «Não»), com alerta.
- **Deflação persistente:** IPC negativo em 12 meses por 2 anos consecutivos **e** PIB real em queda no mesmo período. Deflação com crescimento não aciona o veto.
- **Reservas <2 meses:** Não aplicável aos perfis P1 e P2.
- **EMP:** conta no score (Bloco B) e como veto. **Dupla contagem intencional** — vale para todos os indicadores que estão no score e nos vetos (EMP, inflação, reservas, serviço da dívida, DSA): o score mede o nível de stress; o veto sinaliza rutura e não é aditivo. EMP Não aplicável aos perfis P1 e P2.
- **Conflito armado ativo** (qualquer uma): (a) conflito classificado como «guerra» pelo UCDP (pelo menos 1.000 mortes em combate por ano); (b) ator armado não estatal com controlo territorial sustentado de área relevante (a capital, ou pelo menos 10% do território ou da população) e violência letal em curso. Conflitos de menor intensidade (UCDP 25 a 999 mortes) geram **alerta qualitativo**, não veto. Homicídio criminal sem controlo territorial não conta.
- **Default / debt distress:** só se houver incumprimento, atrasados, reestruturação em curso ou DSA que classifique o país «em debt distress». Risco «alto» é **alerta qualitativo**, não veto (e entra no score pelo indicador do DSA, Bloco C).

**5.2 Teste de funcionalidade do Estado (apenas conflito).** Cada critério é Cumprido, Falhado ou Não verificado.

| Critério | Como verificar |
|---|---|
| 1. Acesso a financiamento externo regular | Rating ≥ BB− **ou** programa do FMI ativo (SMP, ECF, EFF, SBA) com revisões em dia. Sem rating não é, por si só, Falhado |
| 2. Reservas >3 meses | Banco central / FMI |
| 3. Banco central independente | Índice de independência do banco central (ex.: Romelli 2022) ou equivalente; fonte a nomear |
| 4. Instituições eleitorais funcionais | V-Dem / Freedom House / eleições realizadas |
| 5. Serviços públicos na maior parte do território | UNDP / WB / OCHA |

**≥3 Cumpridos = Estado funcional. ≥3 Falhados = não funcional. Caso contrário = indeterminado** (aplica-se a linha «indeterminado» de 4.9).

**5.3 Tabela de verificação de vetos:** obrigatória (Passo 5); o motor gera-a.

## 6. Classificação condicional

Aplica-se quando o fit share <20%, quando a cobertura mínima (4.7) falha, ou quando há vetos existenciais por declarar (Passo 5). A classificação é «Indeterminada — dados insuficientes», com três referências coerentes com 4.10: **Pessimista** = score mínimo (Excluídos a 0); **Central** = score renormalizado dos dados observados; **Optimista** = score máximo (Excluídos a 100). Nenhum dado em falta é preenchido com medianas ou estimativas. O relatório declara: «Classificação indeterminada. Cenário central: X. Cenário pessimista: Y. Cenário optimista: Z.»

## 7. Tier 3 — módulos qualitativos (M1–M16)

Geografia, Segurança, Política, Opinião Pública, Pesquisas Domiciliares, História, Qualidade dos Dados, Género, Juventude/STEM, Digitalização, Segurança Alimentar/Saúde, Migração/Energia, Cultura, Saúde/Ética, Habitação, Condicionais, e o ND-GAIN (risco climático). Leitura qualitativa: não altera os números; entra no parecer como fatores idiossincráticos.

## 8. Limitações

| Limitação | Porquê / mitigação |
|---|---|
| Dados em tempo real | Sem busca, uso o que conheço e declaro a data de referência. O motor ainda não descarrega dados (exige acesso de rede às APIs do Banco Mundial e do FMI) |
| Backtest | Exige dados históricos; o protocolo está na Secção 9.6 |
| Validação por segundo analista | O ficheiro de entrada e o relatório JSON permitem refazer e comparar o cálculo |
| Fonte única | Marcado como Observado, sem triangulação; o fit share reflete isso |
| Agregadores secundários | Citam dados primários com atraso ou erro possíveis; preferir a fonte primária |
| Cálculo manual | Resolvido pelo motor; sem motor, declarar «cálculo manual» e pedir verificação da aritmética |

## 9. Pendências e proposta v7

A proposta v7 está implementada em `config/v7-rascunho.yaml` (herda a v6.7). Cada decisão liga-se ou desliga-se por configuração; correr o mesmo país com as duas configurações mostra o efeito de cada decisão.

**9.1 Construto — dois scores (decisão do autor).** O **Score de Robustez** (A, B, C, D, F1, G e a parte económica de E) classifica. O **Índice de Coesão e Legitimidade** (F2, H e as linhas normativas de E: SIGI, ITUC, suicídio, casamento infantil) é reportado ao lado, sem alterar a classe. Os pesos globais originais mantêm-se dentro de cada score. A cobertura mínima passa a exigir um de E ou F1.

**9.2 Agregação — teto por bloco crítico (decisão do autor).** Se B, C ou D (com cobertura ≥ 50%) tiver score ajustado < 25 → classe máxima Intermédio; dois desses blocos → classe máxima Frágil. Aplica-se antes da escada de vetos.

**9.3 Novos vetos.** Macro: crise bancária sistémica (critérios Laeven–Valencia); racionamento de divisas (passa de −20 a veto). Existencial: hiperinflação (> 100% ao ano; também aciona o veto de inflação, e portanto leva a Crítico); mudança inconstitucional de governo nos últimos 24 meses (com teste de funcionalidade).

**9.4 Novos indicadores (thresholds provisórios).**

| Indicador | Bloco | Peso | Threshold |
|---|---|---|---|
| Rácio de capital bancário (% RWA) | B | 10% | 🟢 >15% · 🟡 10–15% · 🔴 <10% |
| Credit-to-GDP gap (BIS) | B | 10% | 🟢 <2 · 🟡 2–10 · 🔴 >10 p.p. |
| Necessidades brutas de financiamento (% PIB) | C | 10% | 🟢 <10% · 🟡 10–15% · 🔴 >15% |
| Dívida pública em moeda estrangeira (% do total) | C | 5% | 🟢 <20% · 🟡 20–50% · 🔴 >50% |

Pesos revistos: B = IPC 15 · núcleo 10 · REER 10 · juros reais 10 · crédito 10 · NPL 10 · EMP 15 · capital 10 · credit gap 10. C = saldo 18 · receita 15 · juros 12 · dívida 18 · DSA 10 · regras 5 · proteção social 7 · necessidades de financiamento 10 · dívida FX 5.

**9.5 Probabilidade por classe (Monte Carlo).** 2.000 simulações reprodutíveis (semente fixa): cada Excluído é sorteado entre 0 e 100; cada Projeção ou Triangulado leva ruído normal de ±10 pontos no score individual; cada Derivado por substituição ±5. O resultado é a probabilidade de cada classe e o intervalo P5–P95 do score. Na v7 substitui a tabela ±W e a confiança; na v6.7 pode ser ligado como informação adicional.

**9.6 Backtest e calibração (protocolo).**

- **Eventos-alvo:** default soberano, crise bancária sistémica e crise cambial (depreciação > 30% num ano), a partir das bases Laeven–Valencia e da base de defaults do Bank of Canada.
- **Teste:** score em t−1 contra evento em t; medida principal AUC; ajustar cutoffs e pesos para maximizar o poder preditivo, com validação fora da amostra.
- **Países âncora de sanidade:** Suíça e Noruega → Forte; Sri Lanka 2021 e Líbano 2019 → Frágil ou Crítico; Argentina 2018 e Turquia 2018 → vetos ativos. Os testes do motor já incluem âncoras sintéticas (perfil forte → Forte; crise → Crítico).

**9.7 Decisões ainda em aberto.**

- Âmbito: cobrir economias avançadas e emissores de moeda de reserva, ou só emergentes e fronteira? (Os perfis P1 a P3 são provisórios.)
- Significado do SSFSSR e do «CBLD» do documento original (hoje, SSFSSR Não aplicável).
- Peer group: substituir por distribuição de referência fixa por grupo de rendimento.
- Escala estendida abaixo do limiar vermelho; limiares por grupo de rendimento; contágio com canal financeiro.
- Nomes das classes («Moderado» e «Intermédio» soam ambos a meio).
- Limiares provisórios: veto de dívida, REER, juros reais, TFR, conflito armado, janelas de idade, escala do DSA, trajetória (±5 pontos), perfis P1 a P3, e os novos thresholds da v6.6 (pobreza, MPI, IDH-D, LAYS, salário médio, SPAR, PIB per capita logarítmico, dívida por grupo).

## 10. Como pedir uma análise

Indica: (1) o país; (2) o ano de referência; (3) se usas o perfil e o peer group propostos ou defines outros; (4) a configuração (v6.7 ou v7-rascunho). O analista preenche o ficheiro de entrada (modelo: `dados/exemplaria.yaml`) e corre:

```bash
python -m motor analisar dados/<pais>.yaml --config config/v6.7.yaml --html
```

## 11. Resumo das correções

### 11.1 v6.6 → v6.7

| Problema | Correção |
|---|---|
| A trajetória de um bloco podia ser decidida por um só indicador (os restantes estavam nos 100 e saíam da média) | Mínimo de 3 variações válidas para aplicar o multiplicador |
| O DSA só existe para países de baixo rendimento: os emergentes com acesso a mercado ficavam sempre com o indicador Excluído (−10% do Bloco C e menos fit share) | Novo campo «acesso a mercado»: com acesso, o DSA é Não aplicável |
| Um evento de veto não declarado (conflito, default) passava como «Não verificável» sem consequência | Veto existencial por declarar → classificação indeterminada; veto macro por declarar → aviso no topo |
| «Dependência de idosos» ambígua: os limiares (7–14%) não servem para o rácio de dependência (10–50) | Fixado como % da população com 65+ anos |

### 11.2 v6.5 → v6.6

| Problema | Correção |
|---|---|
| Derivados por construção (juros reais, reservas em meses, médias de sub-scores) penalizavam ~45 p.p. com dados perfeitos | Tipo «Derivado por método» sem penalização; «Derivado por substituição» a 25% |
| Penalização fixa de 5 p.p. tornava excluir mais barato do que estimar em indicadores pequenos | Penalização proporcional ao peso global (Projeção e Triangulado 50%; Excluído 100%) |
| PIB per capita como percentil num peer group escolhido por PIB per capita (circular) | Escala logarítmica fixa (método do IDH) |
| GHS Index sem edição desde 2021; PEFA e SIGI fora da janela de 24 meses | Janelas por ciclo de publicação (2/3/5/6 anos); SPAR da OMS em vez do GHS |
| Dívida em moeda local sem threshold fixo; veto de dívida dependente do peer group | Thresholds por grupo (avançada, emergente, fronteira, FX); veto usa o limiar vermelho sem peer group |
| ICR reduzia com EMP negativo; pesos de comércio sem renormalização | EMP_norm truncado em 0; pesos renormalizados |
| Cobertura interna contava os Não aplicáveis como falta | Cobertura sobre os pesos aplicáveis |
| Cobertura mínima vaga («dados em 5 blocos») | Cobertura interna ≥ 50% em 5 blocos |
| Viés de teto na trajetória | Indicadores nos 100 nos dois anos saem da média |
| Ordem dos ajustes indefinida nos extremos | Pipeline único aplicado ao central, aos extremos e às simulações |
| Indicadores sem threshold (pobreza, MPI, IDH-D, LAYS, salário médio) eram sempre Excluídos | Thresholds provisórios marcados |
| Indicadores duplos e escalas alternativas sem regra | Média dos sub-scores; mapeamentos V-Dem × 100, CPI em percentil, PEFA por letra, ITUC 5+ = 5 |
| Unidades em falta (balança, produção industrial, varejo) | Unidades fixadas |
| DSA contradizia a regra 100/50/0 | Declarado como escala própria |
| Dupla contagem só justificada para o EMP | Regra geral para todos os indicadores no score e nos vetos |
| Veto existencial sem teste (default) sem linha na escada | Segue a linha «Estado funcional» |
| SSFSSR Excluído penalizava o fit share por falta de definição do método | Não aplicável até haver definição |
| Saída única vs. dois resultados no Estado indeterminado | Saída com duas linhas |
| Cálculo manual no chat | Motor em código com configuração versionada e 37 testes |

## 12. Glossário

| Sigla | Significado e definição |
|---|---|
| EMP | Pressão sobre o mercado cambial. EMP mensal = Δ% do câmbio nominal face à moeda âncora (depreciação positiva) − (σe/σr) × Δ% das reservas brutas + (σe/σi) × Δ da taxa de política, com os σ dos últimos 10 anos. EMP em dp = (média dos últimos 12 meses − média de 10 anos) / desvio-padrão de 10 anos. Definição provisória |
| REER | Taxa de câmbio real efetiva |
| ICR | Índice de contágio regional (4.5) |
| SSFSSR | Definição pendente: o autor deve confirmar o significado |
| LAYS | Anos de escolaridade ajustados pela aprendizagem (Banco Mundial) |
| SIGI | Índice de instituições sociais e género (OCDE) |
| SPAR | States Parties Self-Assessment Annual Reporting do Regulamento Sanitário Internacional (OMS); substitui o GHS Index |
| GHS | Índice de segurança sanitária global (retirado na v6.6) |
| ITUC | Índice global de direitos laborais da Confederação Sindical Internacional |
| GRI | Índice de restrições governamentais à religião (Pew) |
| PEFA | Avaliação da despesa pública e responsabilidade financeira |
| WGI | Indicadores de governança mundial do Banco Mundial (GE = eficácia governamental) |
| EGDI | Índice de desenvolvimento de governo eletrónico da ONU |
| ND-GAIN | Índice de adaptação climática de Notre Dame |
| HHI | Índice de Herfindahl-Hirschman (concentração) |
| Basic Balance | Conta corrente mais IED líquido, em % do PIB |
| DSA / SRDSF | Análise de sustentabilidade da dívida do Banco Mundial e do FMI; quadro de risco soberano e sustentabilidade da dívida |
| NEET | Jovens que não estudam, não trabalham nem se formam |
| OOP | Despesa de saúde paga diretamente pelas famílias |
| IDH-D | IDH ajustado pela desigualdade |
| MPI | Índice de pobreza multidimensional (PNUD/OPHI) |
| FBKF | Formação bruta de capital fixo |
| FX | Dívida predominantemente em moeda estrangeira |
| UCDP | Uppsala Conflict Data Program |
| RWA | Ativos ponderados pelo risco |
| CBLD | Sigla do documento original, significado a confirmar (usar o índice de independência do banco central, 5.2) |
| Monte Carlo | Simulação repetida com sorteio dos valores incertos, para estimar a probabilidade de cada classe |
