# Afghanistan — Análise de país (método v6.7)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

> ⚠️ **Eventos de veto por declarar:** Conflito armado ativo; Default / debt distress. A classificação fica indeterminada até serem declarados no ficheiro de dados (secção `eventos`).

## Saída obrigatória

**Método: v6.7 · Classificação: Indeterminada — eventos de veto por declarar · Score: 40,4/100 · Fit share: 51% · Vetos: 0 macro + 0 existencial · Incerteza: ±15 · Confiança: —**

Classificação indeterminada (vetos existenciais por declarar: Conflito armado ativo, Default / debt distress). Cenário central: 40,4. Cenário pessimista: 21,0. Cenário optimista: 69,4.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 10,0% | 16,9 | ×1,00 — estável (-1,9 pontos) | 16,9 | 95% | `███░░░░░░░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 100,0 | ×1,00 — série de 5 anos em 1/8 indicadores — ×1,00 declarado | 100,0 | 20% ⚠ Parcial | `████████████████████` |
| C Fiscal | 15,0% | 84,8 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 84,8 | 75% | `█████████████████░░░` |
| D Setor Externo | 18,0% | 37,0 | ×1,00 — série de 5 anos em 2/10 indicadores — ×1,00 declarado | 37,0 | 29% ⚠ Parcial | `███████░░░░░░░░░░░░░` |
| E Trabalho e Social | 18,0% | 0,7 | ×1,00 — série de 5 anos em 3/18 indicadores — ×1,00 declarado | 0,7 | 38% ⚠ Parcial | `░░░░░░░░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 16,2 | ×0,95 — deteriorando (-12,1 pontos) | 15,4 | 60% | `███░░░░░░░░░░░░░░░░░` |
| F2 Qualidade Institucional | 7,0% | 0,0 | ×1,00 — estável (+0,0 pontos) | 0,0 | 57% | `░░░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 58,8 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 58,8 | 85% | `████████████░░░░░░░░` |
| H Liberdade Religiosa | 5,0% | — | ×1,00 — série de 5 anos em 0/1 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 7,6 | 55,0 | Não |  | Limiar: threshold fixo (fronteira) |
| Reservas < 2 meses de importações | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Inflação > 25% ou deflação persistente com recessão | macro | 3,6 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | — | 40,0 | Não verificável |  | Sem dado válido |
| Conflito armado ativo | existencial | — | — | Não verificável |  | Evento não declarado |
| Default / debt distress | existencial | — | — | Não verificável |  | Evento não declarado e sem DSA |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 1,50 | 2025 | Observado | 25,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 2 236,20 | 2024 | Observado | 18,6 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 17,03 | 2024 | Observado | 0,7 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 1,89 | 2024 | Derivado (substituição) | 63,1 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 51,63 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 8,42 | 2024 | Observado | 6,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 3,60 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | 12,14 | 2017 | Excluído | — | 10% | Fora da janela de idade (8 anos > 2) |
| Crédito ao setor privado (% PIB) | 3,10 | 2020 | Excluído | — | 15% | Fora da janela de idade (5 anos > 2) |
| NPLs (% crédito) | 8,89 | 2018 | Excluído | — | 15% | Fora da janela de idade (7 anos > 2) |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -0,49 | 2025 | Observado | 90,2 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 20,39 | 2025 | Observado | 53,9 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 0,23 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 7,60 | 2025 | Observado | 100,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -52,36 | 2024 | Observado | 0,0 | 7% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -37,90 | 2025 | Observado | 0,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 16,63 | 2020 | Excluído | — | 13% | Fora da janela de idade (5 anos > 2) |
| Dívida externa (% PIB; líquida em P1/P3) | 18,73 | 2024 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 2,67 | 2020 | Excluído | — | 13% | Fora da janela de idade (5 anos > 2) |
| Basic Balance (CC + IED líquido, % PIB) | -38,02 | 2020 | Excluído | — | 8% | Fora da janela de idade (5 anos > 2) |
| Remessas (% PIB) | 3,95 | 2020 | Excluído | — | 8% | Fora da janela de idade (5 anos > 2) |
| Concentração exportadora (HHI por produto) | — | — | Excluído | — | 8% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 13,35 | 2025 | Observado | 0,0 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › Informalidade (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | 43,77 | 2021 | Observado | 0,0 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Gini + Pobreza + IDH-D › Gini (0–1) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | 48,30 | 2024 | Observado | 0,0 | 15% × 60% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | 77,14 | 2023 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 10,85 | 2020 | Excluído | — | 10% × 60% | Fora da janela de idade (5 anos > 3) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | 5,05 | 2020 | Observado | 0,0 | 10% × 40% | Banco Mundial WDI (HD.HCI.LAYS) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| SIGI (género) | — | — | Excluído | — | 5% | Sem dados |
| IHR SPAR da OMS (substitui o GHS Index) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | 3,60 | 2021 | Excluído | — | 5% | Fora da janela de idade (4 anos > 3) |
| Casamento infantil (%) | 28,70 | 2023 | Observado | 6,5 | 5% | Banco Mundial WDI (SP.M18.2024.FE.ZS) |
| ITUC Global Rights Index (1–5+; 5+ = 5) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › PEFA (nota global) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 0,98 | 2025 | Derivado (método) | 0,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 80,83 | 2024 | Observado | 88,1 | 20% × 34% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 54,50 | 2024 | Observado | 41,4 | 20% × 33% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 87,80 | 2024 | Observado | 64,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 60,10 | 2024 | Observado | 0,0 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 16,09 | 2024 | Observado | 0,0 | 15% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | -1,82 | 2024 | Derivado (método) | 0,0 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |

### F2. Qualidade Institucional

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governança (4 dimensões WGI) › WGI Voice & Accountability (percentil) | 0,49 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Governança (4 dimensões WGI) › WGI Political Stability (percentil) | 3,40 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governança (4 dimensões WGI) › WGI Regulatory Quality (percentil) | 6,86 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governança (4 dimensões WGI) › WGI Control of Corruption (percentil; ou CPI em percentil) | 9,22 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Qualidade democrática (FH 0–100; V-Dem × 100) | — | — | Excluído | — | 31% | Sem dados |
| WGI Rule of Law (percentil) | 2,43 | 2025 | Derivado (método) | 0,0 | 25% | Banco Mundial WGI (GOV_WGI_RL.EST) |
| Liberdade de imprensa (posição RSF) | — | — | Excluído | — | 12% | Sem dados |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 4,76 | 2024 | Observado | 0,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 2,43 | 2025 | Observado | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,17 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdade Religiosa

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 100% | Sem dados |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
