# Lesotho — Análise de país (método v6.7)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

> ⚠️ **Eventos de veto por declarar:** Conflito armado ativo; Default / debt distress. A classificação fica indeterminada até serem declarados no ficheiro de dados (secção `eventos`).

## Saída obrigatória

**Método: v6.7 · Classificação: Indeterminada — eventos de veto por declarar · Score: 61,7/100 · Fit share: 64% · Vetos: 0 macro + 0 existencial · Incerteza: ±15 · Confiança: —**

Classificação indeterminada (vetos existenciais por declarar: Conflito armado ativo, Default / debt distress). Cenário central: 61,7. Cenário pessimista: 40,6. Cenário optimista: 76,5.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 10,0% | 44,3 | ×1,00 — estável (+1,0 pontos) | 44,3 | 95% | `█████████░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 78,5 | ×1,05 — melhorando (+18,4 pontos) | 82,4 | 70% | `████████████████░░░░` |
| C Fiscal | 15,0% | 80,8 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 80,8 | 75% | `████████████████░░░░` |
| D Setor Externo | 18,0% | 64,1 | ×1,05 — melhorando (+40,5 pontos) | 67,3 | 74% | `█████████████░░░░░░░` |
| E Trabalho e Social | 18,0% | 21,9 | ×1,00 — série de 5 anos em 4/18 indicadores — ×1,00 declarado | 21,9 | 38% ⚠ Parcial | `████░░░░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 20,7 | ×1,05 — melhorando (+9,1 pontos) | 21,7 | 60% | `████░░░░░░░░░░░░░░░░` |
| F2 Qualidade Institucional | 7,0% | 37,2 | ×1,00 — estável (+1,6 pontos) | 37,2 | 57% | `███████░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 93,2 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 93,2 | 85% | `███████████████████░` |
| H Liberdade Religiosa | 5,0% | — | ×1,00 — série de 5 anos em 0/1 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 49,4 | 55,0 | Não |  | Limiar: threshold fixo (fronteira) |
| Reservas < 2 meses de importações | macro | 5,5 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 4,0 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | 5,2 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | — | — | Não verificável |  | Evento não declarado |
| Default / debt distress | existencial | — | — | Não verificável |  | Evento não declarado e sem DSA |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 1,50 | 2025 | Observado | 25,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 3 184,12 | 2025 | Observado | 26,8 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 30,89 | 2025 | Observado | 100,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 0,44 | 2025 | Derivado (substituição) | 14,7 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 30,88 | 2025 | Observado | 30,4 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 12,07 | 2024 | Observado | 58,1 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 4,00 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 1,67 | 2025 | Derivado (método) | 100,0 | 10% | Banco Mundial WDI (PX.REX.REER); |REER / média dos 10 anos anteriores − 1| |
| Taxa de juros real ex-post (p.p.) | 4,92 | 2024 | Derivado (substituição) | 77,0 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| Crédito ao setor privado (% PIB) | 24,30 | 2024 | Observado | 21,5 | 15% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| NPLs (% crédito) | 4,27 | 2024 | Observado | 93,3 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | 6,43 | 2025 | Observado | 100,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 54,72 | 2025 | Observado | 100,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 2,81 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 49,40 | 2025 | Observado | 28,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -54,92 | 2025 | Observado | 0,0 | 7% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -1,20 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 5,53 | 2024 | Observado | 84,4 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 62,97 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 5,21 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | 0,10 | 2025 | Derivado (método) | 100,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 20,79 | 2025 | Observado | 28,1 | 8% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| Concentração exportadora (HHI por produto) | — | — | Excluído | — | 8% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 16,32 | 2025 | Observado | 0,0 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › Informalidade (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | 37,98 | 2024 | Observado | 0,0 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,45 | 2017 | Excluído | — | 15% × 40% | Fora da janela de idade (8 anos > 5) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 41,90 | 2017 | Excluído | — | 15% × 40% | Fora da janela de idade (8 anos > 5) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | 56,30 | 2024 | Observado | 0,0 | 15% × 60% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | 13,20 | 2023 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 9,94 | 2018 | Excluído | — | 10% × 60% | Fora da janela de idade (7 anos > 3) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | 6,31 | 2020 | Observado | 7,9 | 10% × 40% | Banco Mundial WDI (HD.HCI.LAYS) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| SIGI (género) | — | — | Excluído | — | 5% | Sem dados |
| IHR SPAR da OMS (substitui o GHS Index) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | 28,66 | 2021 | Excluído | — | 5% | Fora da janela de idade (4 anos > 3) |
| Casamento infantil (%) | 13,40 | 2024 | Observado | 83,0 | 5% | Banco Mundial WDI (SP.M18.2024.FE.ZS) |
| ITUC Global Rights Index (1–5+; 5+ = 5) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › PEFA (nota global) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 24,51 | 2025 | Derivado (método) | 0,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 78,08 | 2024 | Observado | 80,2 | 20% × 34% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 47,89 | 2024 | Observado | 22,5 | 20% × 33% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 60,60 | 2024 | Observado | 0,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 70,33 | 2024 | Observado | 1,1 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 51,80 | 2024 | Observado | 54,5 | 15% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 0,73 | 2025 | Derivado (método) | 36,6 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |

### F2. Qualidade Institucional

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governança (4 dimensões WGI) › WGI Voice & Accountability (percentil) | 53,96 | 2025 | Derivado (método) | 79,9 | 32% × 25% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Governança (4 dimensões WGI) › WGI Political Stability (percentil) | 43,20 | 2025 | Derivado (método) | 44,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governança (4 dimensões WGI) › WGI Regulatory Quality (percentil) | 34,31 | 2025 | Derivado (método) | 14,4 | 32% × 25% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governança (4 dimensões WGI) › WGI Control of Corruption (percentil; ou CPI em percentil) | 46,60 | 2025 | Derivado (método) | 55,3 | 32% × 25% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Qualidade democrática (FH 0–100; V-Dem × 100) | — | — | Excluído | — | 31% | Sem dados |
| WGI Rule of Law (percentil) | 36,89 | 2025 | Derivado (método) | 23,0 | 25% | Banco Mundial WGI (GOV_WGI_RL.EST) |
| Liberdade de imprensa (posição RSF) | — | — | Excluído | — | 12% | Sem dados |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 2,66 | 2024 | Observado | 83,6 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 3,88 | 2025 | Observado | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,22 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdade Religiosa

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 100% | Sem dados |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
