# Dominican Republic — Análise de país (método v6.7)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: emergente

> ⚠️ **Eventos de veto por declarar:** Conflito armado ativo; Default / debt distress. A classificação fica indeterminada até serem declarados no ficheiro de dados (secção `eventos`).

## Saída obrigatória

**Método: v6.7 · Classificação: Indeterminada — eventos de veto por declarar · Score: 66,9/100 · Fit share: 69% · Vetos: 0 macro + 0 existencial · Incerteza: ±15 · Confiança: —**

Classificação indeterminada (vetos existenciais por declarar: Conflito armado ativo, Default / debt distress). Cenário central: 66,9. Cenário pessimista: 46,5. Cenário optimista: 77,2.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 10,0% | 70,8 | ×1,05 — melhorando (+15,5 pontos) | 74,3 | 95% | `███████████████░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 78,1 | ×1,05 — melhorando (+7,3 pontos) | 82,0 | 70% | `████████████████░░░░` |
| C Fiscal | 15,0% | 45,4 | ×1,05 — melhorando (+38,5 pontos) | 47,7 | 83% | `██████████░░░░░░░░░░` |
| D Setor Externo | 18,0% | 45,1 | ×1,00 — estável (+1,0 pontos) | 45,1 | 83% | `█████████░░░░░░░░░░░` |
| E Trabalho e Social | 18,0% | 67,8 | ×1,00 — série de 5 anos em 6/18 indicadores — ×1,00 declarado | 67,8 | 52% | `██████████████░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 80,8 | ×1,05 — melhorando (+28,0 pontos) | 84,8 | 60% | `█████████████████░░░` |
| F2 Qualidade Institucional | 7,0% | 82,9 | ×1,05 — melhorando (+33,6 pontos) | 87,1 | 57% | `█████████████████░░░` |
| G Demografia e Migração | 10,0% | 93,0 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 93,0 | 85% | `███████████████████░` |
| H Liberdade Religiosa | 5,0% | — | ×1,00 — série de 5 anos em 0/1 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 59,0 | 70,0 | Não |  | Limiar: threshold fixo (emergente) |
| Reservas < 2 meses de importações | macro | 4,0 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 3,9 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | 23,5 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | — | — | Não verificável |  | Evento não declarado |
| Default / debt distress | existencial | — | — | Não verificável |  | Evento não declarado e sem DSA |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 2,10 | 2025 | Observado | 55,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 28 721,10 | 2025 | Observado | 77,8 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 24,87 | 2025 | Observado | 100,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 0,22 | 2025 | Derivado (substituição) | 7,2 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 7,01 | 2025 | Observado | 100,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 12,26 | 2025 | Observado | 60,9 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 3,90 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 6,55 | 2025 | Derivado (método) | 100,0 | 10% | Banco Mundial WDI (PX.REX.REER); |REER / média dos 10 anos anteriores − 1| |
| Taxa de juros real ex-post (p.p.) | 10,53 | 2024 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| Crédito ao setor privado (% PIB) | 32,85 | 2025 | Observado | 64,2 | 15% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| NPLs (% crédito) | 1,72 | 2025 | Observado | 100,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -0,11 | 2025 | Observado | 97,8 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 15,76 | 2025 | Observado | 7,6 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 21,90 | 2025 | Derivado (método) | 0,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 59,00 | 2025 | Observado | 55,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -4,22 | 2025 | Observado | 15,7 | 7% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -1,20 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 3,97 | 2025 | Observado | 32,4 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 47,03 | 2025 | Derivado (substituição) | 14,8 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 23,49 | 2025 | Observado | 15,1 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | 2,75 | 2025 | Derivado (método) | 100,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 9,74 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| Concentração exportadora (HHI por produto) | — | — | Excluído | — | 8% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | 94,19 | 2024 | Observado | 0,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 5,09 | 2025 | Observado | 98,2 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › Informalidade (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | 24,69 | 2025 | Observado | 2,1 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,39 | 2024 | Observado | 60,0 | 15% × 40% | Banco Mundial WDI (SI.POV.GINI) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 0,80 | 2024 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.DDAY) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | 27,70 | 2024 | Observado | 49,2 | 15% × 60% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | 25,06 | 2023 | Observado | 74,7 | 15% × 40% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 57,65 | 2024 | Observado | 100,0 | 10% × 60% | Banco Mundial WDI (SE.TER.ENRR) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | 6,56 | 2020 | Observado | 14,0 | 10% × 40% | Banco Mundial WDI (HD.HCI.LAYS) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| SIGI (género) | — | — | Excluído | — | 5% | Sem dados |
| IHR SPAR da OMS (substitui o GHS Index) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | 4,20 | 2021 | Excluído | — | 5% | Fora da janela de idade (4 anos > 3) |
| Casamento infantil (%) | 31,50 | 2019 | Excluído | — | 5% | Fora da janela de idade (6 anos > 5) |
| ITUC Global Rights Index (1–5+; 5+ = 5) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › PEFA (nota global) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 49,51 | 2025 | Derivado (método) | 98,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 97,46 | 2024 | Observado | 100,0 | 20% × 34% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 90,12 | 2024 | Observado | 100,0 | 20% × 33% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 99,50 | 2024 | Observado | 100,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 93,71 | 2024 | Observado | 79,0 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 91,00 | 2024 | Observado | 100,0 | 15% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 0,24 | 2025 | Derivado (método) | 12,2 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |

### F2. Qualidade Institucional

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governança (4 dimensões WGI) › WGI Voice & Accountability (percentil) | 60,40 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Governança (4 dimensões WGI) › WGI Political Stability (percentil) | 66,50 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governança (4 dimensões WGI) › WGI Regulatory Quality (percentil) | 61,27 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governança (4 dimensões WGI) › WGI Control of Corruption (percentil; ou CPI em percentil) | 56,31 | 2025 | Derivado (método) | 87,7 | 32% × 25% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Qualidade democrática (FH 0–100; V-Dem × 100) | — | — | Excluído | — | 31% | Sem dados |
| WGI Rule of Law (percentil) | 49,51 | 2025 | Derivado (método) | 65,0 | 25% | Banco Mundial WGI (GOV_WGI_RL.EST) |
| Liberdade de imprensa (posição RSF) | — | — | Excluído | — | 12% | Sem dados |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 2,22 | 2024 | Observado | 100,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 8,19 | 2025 | Observado | 83,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,31 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdade Religiosa

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 100% | Sem dados |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
