# Bermuda — Análise de país (método v6.7)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: emergente

> ⚠️ **Eventos de veto por declarar:** Conflito armado ativo; Default / debt distress. A classificação fica indeterminada até serem declarados no ficheiro de dados (secção `eventos`).

## Saída obrigatória

**Método: v6.7 · Classificação: Indeterminada — dados insuficientes e eventos de veto por declarar · Score: 48,0/100 · Fit share: 25% · Vetos: 0 macro + 0 existencial · Incerteza: ±25 · Confiança: —**

Classificação indeterminada (vetos existenciais por declarar: Conflito armado ativo, Default / debt distress; cobertura mínima falhada (blocos com dados: A, G)). Cenário central: 48,0. Cenário pessimista: 11,7. Cenário optimista: 87,4.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 10,0% | 45,5 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 45,5 | 55% | `█████████░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | — | ×1,00 — série de 5 anos em 0/8 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| C Fiscal | 15,0% | — | ×1,00 — série de 5 anos em 0/6 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| D Setor Externo | 18,0% | 49,4 | ×1,00 — série de 5 anos em 2/10 indicadores — ×1,00 declarado | 49,4 | 16% ⚠ Parcial | `██████████░░░░░░░░░░` |
| E Trabalho e Social | 18,0% | 0,0 | ×1,00 — série de 5 anos em 1/18 indicadores — ×1,00 declarado | 0,0 | 6% ⚠ Parcial | `░░░░░░░░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 97,4 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 97,4 | 40% ⚠ Parcial | `███████████████████░` |
| F2 Qualidade Institucional | 7,0% | 100,0 | ×1,00 — todos os indicadores com série estão nos 100 — estável | 100,0 | 49% ⚠ Parcial | `████████████████████` |
| G Demografia e Migração | 10,0% | 18,2 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 18,2 | 85% | `████░░░░░░░░░░░░░░░░` |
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
| Crescimento do PIB real (%) | — | — | Excluído | — | 25% | Sem dados |
| PIB per capita PPP (USD int.) | 118 727,97 | 2024 | Observado | 100,0 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 11,04 | 2024 | Observado | 0,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 4,66 | 2024 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | — | — | Excluído | — | 15% | Sem dados |
| VA da manufatura (% PIB) | 0,31 | 2024 | Observado | 0,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | — | — | Excluído | — | 20% | Sem dados |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | — | — | Excluído | — | 10% | Derivado sem entradas: taxa_politica, inflacao_ipc |
| Crédito ao setor privado (% PIB) | — | — | Excluído | — | 15% | Sem dados |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | — | — | Excluído | — | 22% | Sem dados |
| Receita (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Juros (% receita) | — | — | Excluído | — | 13% | Sem dados |
| Dívida pública (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | 30,09 | 2024 | Observado | 100,0 | 7% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | — | — | Excluído | — | 10% | Sem dados |
| Reservas brutas (meses de importações) | — | — | Excluído | — | 13% | Derivado sem entradas: reservas_brutas, importacoes_bs |
| Dívida externa (% PIB; líquida em P1/P3) | — | — | Excluído | — | 10% | Sem dados |
| Serviço da dívida externa (% exportações) | — | — | Excluído | — | 13% | Sem dados |
| Basic Balance (CC + IED líquido, % PIB) | — | — | Excluído | — | 8% | Derivado sem entradas: conta_corrente |
| Remessas (% PIB) | 24,23 | 2024 | Observado | 5,1 | 8% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| Concentração exportadora (HHI por produto) | — | — | Excluído | — | 8% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › Informalidade (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | 6,79 | 2010 | Excluído | — | 20% × 20% | Fora da janela de idade (15 anos > 5) |
| Gini + Pobreza + IDH-D › Gini (0–1) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | — | — | Excluído | — | 15% × 60% | Sem dados |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 17,34 | 2023 | Observado | 0,0 | 10% × 60% | Banco Mundial WDI (SE.TER.ENRR) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | — | — | Excluído | — | 10% × 40% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| SIGI (género) | — | — | Excluído | — | 5% | Sem dados |
| IHR SPAR da OMS (substitui o GHS Index) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | — | — | Excluído | — | 5% | Sem dados |
| Casamento infantil (%) | — | — | Excluído | — | 5% | Sem dados |
| ITUC Global Rights Index (1–5+; 5+ = 5) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › PEFA (nota global) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 89,71 | 2025 | Derivado (método) | 100,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 34% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 99,94 | 2024 | Observado | 100,0 | 20% × 33% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 96,68 | 2024 | Observado | 88,9 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 98,37 | 2017 | Excluído | — | 15% × 33% | Fora da janela de idade (8 anos > 3) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | — | — | Excluído | — | 15% | Sem dados |

### F2. Qualidade Institucional

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governança (4 dimensões WGI) › WGI Voice & Accountability (percentil) | 83,33 | 2017 | Excluído | — | 32% × 25% | Fora da janela de idade (8 anos > 3) |
| Governança (4 dimensões WGI) › WGI Political Stability (percentil) | 83,98 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governança (4 dimensões WGI) › WGI Regulatory Quality (percentil) | 75,49 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governança (4 dimensões WGI) › WGI Control of Corruption (percentil; ou CPI em percentil) | 84,47 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Qualidade democrática (FH 0–100; V-Dem × 100) | — | — | Excluído | — | 31% | Sem dados |
| WGI Rule of Law (percentil) | 78,16 | 2025 | Derivado (método) | 100,0 | 25% | Banco Mundial WGI (GOV_WGI_RL.EST) |
| Liberdade de imprensa (posição RSF) | — | — | Excluído | — | 12% | Sem dados |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 1,41 | 2024 | Observado | 1,3 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 22,61 | 2025 | Observado | 0,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,00 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdade Religiosa

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 100% | Sem dados |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
