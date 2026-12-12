# Eritrea — Análise de país (método v6.7)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

> ⚠️ **Eventos de veto por declarar:** Conflito armado ativo; Default / debt distress. A classificação fica indeterminada até serem declarados no ficheiro de dados (secção `eventos`).

## Saída obrigatória

**Método: v6.7 · Classificação: Indeterminada — dados insuficientes e eventos de veto por declarar · Score: 38,0/100 · Fit share: 20% · Vetos: 0 macro + 0 existencial · Incerteza: ±20 · Confiança: —**

Classificação indeterminada (vetos existenciais por declarar: Conflito armado ativo, Default / debt distress; cobertura mínima falhada (blocos com dados: F2, G)). Cenário central: 38,0. Cenário pessimista: 7,3. Cenário optimista: 87,0.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 10,0% | 0,0 | ×1,00 — série de 5 anos em 1/7 indicadores — ×1,00 declarado | 0,0 | 15% ⚠ Parcial | `░░░░░░░░░░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | — | ×1,00 — série de 5 anos em 0/8 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| C Fiscal | 15,0% | — | ×1,00 — série de 5 anos em 0/7 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| D Setor Externo | 18,0% | — | ×1,00 — série de 5 anos em 0/10 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| E Trabalho e Social | 18,0% | 61,7 | ×1,00 — série de 5 anos em 3/18 indicadores — ×1,00 declarado | 61,7 | 24% ⚠ Parcial | `████████████░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 0,0 | ×1,00 — série de 5 anos em 3/10 indicadores — ×1,00 declarado | 0,0 | 27% ⚠ Parcial | `░░░░░░░░░░░░░░░░░░░░` |
| F2 Qualidade Institucional | 7,0% | 0,0 | ×1,00 — estável (+0,0 pontos) | 0,0 | 57% | `░░░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 58,8 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 58,8 | 85% | `████████████░░░░░░░░` |
| H Liberdade Religiosa | 5,0% | — | ×1,00 — série de 5 anos em 0/1 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | — | — | Não verificável |  | Dívida pública sem dado válido |
| Reservas < 2 meses de importações | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Inflação > 25% ou deflação persistente com recessão | macro | — | 25,0 | Não verificável |  | Sem dado válido |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | — | 40,0 | Não verificável |  | Sem dado válido |
| Conflito armado ativo | existencial | — | — | Não verificável |  | Evento não declarado |
| Default / debt distress | existencial | — | — | Não verificável |  | Evento não declarado e sem DSA |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 3,80 | 2019 | Excluído | — | 25% | Fora da janela de idade (6 anos > 2) |
| PIB per capita PPP (USD int.) | 1 742,32 | 2011 | Excluído | — | 15% | Fora da janela de idade (14 anos > 2) |
| FBKF (% PIB) | 12,63 | 2011 | Excluído | — | 20% | Fora da janela de idade (14 anos > 2) |
| Produção industrial (var. anual %) | -0,24 | 2009 | Excluído | — | 10% | Fora da janela de idade (16 anos > 2) |
| Emprego na agricultura (% emprego) | 55,48 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 5,49 | 2009 | Excluído | — | 10% | Fora da janela de idade (16 anos > 2) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 1,30 | 2019 | Excluído | — | 20% | Fora da janela de idade (6 anos > 2) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | — | — | Excluído | — | 10% | Derivado sem entradas: taxa_politica |
| Crédito ao setor privado (% PIB) | 53,24 | 2014 | Excluído | — | 15% | Fora da janela de idade (11 anos > 2) |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | 4,48 | 2019 | Excluído | — | 22% | Fora da janela de idade (6 anos > 2) |
| Receita (% PIB) | 33,97 | 2019 | Excluído | — | 20% | Fora da janela de idade (6 anos > 2) |
| Juros (% receita) | 5,18 | 2019 | Excluído | — | 13% | Fora da janela de idade (6 anos > 2) |
| Dívida pública (% PIB) | 260,40 | 2019 | Excluído | — | 20% | Fora da janela de idade (6 anos > 2) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -11,08 | 2011 | Excluído | — | 7% | Fora da janela de idade (14 anos > 2) |
| Conta corrente (% PIB) | 13,00 | 2019 | Excluído | — | 10% | Fora da janela de idade (6 anos > 2) |
| Reservas brutas (meses de importações) | 0,85 | 2000 | Excluído | — | 13% | Fora da janela de idade (25 anos > 2) |
| Dívida externa (% PIB; líquida em P1/P3) | 51,48 | 2011 | Excluído | — | 10% | Fora da janela de idade (14 anos > 2) |
| Serviço da dívida externa (% exportações) | 4,29 | 2000 | Excluído | — | 13% | Fora da janela de idade (25 anos > 2) |
| Basic Balance (CC + IED líquido, % PIB) | 16,95 | 2000 | Excluído | — | 8% | Fora da janela de idade (25 anos > 2) |
| Remessas (% PIB) | 0,47 | 2000 | Excluído | — | 8% | Fora da janela de idade (25 anos > 2) |
| Concentração exportadora (HHI por produto) | — | — | Excluído | — | 8% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | 34,79 | 2004 | Excluído | — | 8% | Fora da janela de idade (21 anos > 3) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 5,98 | 2025 | Observado | 80,4 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › Informalidade (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | — | — | Excluído | — | 20% × 20% | Sem dados |
| Gini + Pobreza + IDH-D › Gini (0–1) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | 24,70 | 2024 | Observado | 61,2 | 15% × 60% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | 48,45 | 2023 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 3,20 | 2016 | Excluído | — | 10% × 60% | Fora da janela de idade (9 anos > 3) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | — | — | Excluído | — | 10% × 40% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| SIGI (género) | — | — | Excluído | — | 5% | Sem dados |
| IHR SPAR da OMS (substitui o GHS Index) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | 13,23 | 2021 | Excluído | — | 5% | Fora da janela de idade (4 anos > 3) |
| Casamento infantil (%) | 40,70 | 2010 | Excluído | — | 5% | Fora da janela de idade (15 anos > 5) |
| ITUC Global Rights Index (1–5+; 5+ = 5) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › PEFA (nota global) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 4,90 | 2025 | Derivado (método) | 0,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 51,85 | 2016 | Excluído | — | 20% × 34% | Fora da janela de idade (9 anos > 3) |
| Infraestrutura básica › Acesso a saneamento (%) | 11,94 | 2016 | Excluído | — | 20% × 33% | Fora da janela de idade (9 anos > 3) |
| Infraestrutura básica › Acesso a eletricidade (%) | 55,30 | 2024 | Observado | 0,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 59,12 | 2022 | Observado | 0,0 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 14,35 | 2020 | Excluído | — | 15% × 33% | Fora da janela de idade (5 anos > 3) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | — | — | Excluído | — | 15% | Sem dados |

### F2. Qualidade Institucional

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governança (4 dimensões WGI) › WGI Voice & Accountability (percentil) | 0,00 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Governança (4 dimensões WGI) › WGI Political Stability (percentil) | 22,33 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governança (4 dimensões WGI) › WGI Regulatory Quality (percentil) | 0,00 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governança (4 dimensões WGI) › WGI Control of Corruption (percentil; ou CPI em percentil) | 1,94 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Qualidade democrática (FH 0–100; V-Dem × 100) | — | — | Excluído | — | 31% | Sem dados |
| WGI Rule of Law (percentil) | 3,40 | 2025 | Derivado (método) | 0,0 | 25% | Banco Mundial WGI (GOV_WGI_RL.EST) |
| Liberdade de imprensa (posição RSF) | — | — | Excluído | — | 12% | Sem dados |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 3,68 | 2024 | Observado | 0,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 4,26 | 2025 | Observado | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,19 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdade Religiosa

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 100% | Sem dados |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
