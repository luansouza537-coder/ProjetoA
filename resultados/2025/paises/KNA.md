# St. Kitts and Nevis — Análise de país (método v6.7)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: emergente

> ⚠️ **Eventos de veto por declarar:** Conflito armado ativo; Default / debt distress. A classificação fica indeterminada até serem declarados no ficheiro de dados (secção `eventos`).

## Saída obrigatória

**Método: v6.7 · Classificação: Indeterminada — eventos de veto por declarar · Score: 59,6/100 · Fit share: 51% · Vetos: 0 macro + 0 existencial · Incerteza: ±15 · Confiança: —**

Classificação indeterminada (vetos existenciais por declarar: Conflito armado ativo, Default / debt distress). Cenário central: 59,6. Cenário pessimista: 30,6. Cenário optimista: 79,5.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 10,0% | 45,2 | ×1,05 — melhorando (+28,8 pontos) | 47,4 | 60% | `█████████░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 78,6 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 78,6 | 70% | `████████████████░░░░` |
| C Fiscal | 15,0% | 59,1 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 59,1 | 83% | `████████████░░░░░░░░` |
| D Setor Externo | 18,0% | 36,6 | ×1,00 — série de 5 anos em 4/10 indicadores — ×1,00 declarado | 36,6 | 42% ⚠ Parcial | `███████░░░░░░░░░░░░░` |
| E Trabalho e Social | 18,0% | 60,8 | ×1,00 — série de 5 anos em 2/18 indicadores — ×1,00 declarado | 60,8 | 20% ⚠ Parcial | `████████████░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 100,0 | ×1,00 — série de 5 anos em 4/10 indicadores — ×1,00 declarado | 100,0 | 32% ⚠ Parcial | `████████████████████` |
| F2 Qualidade Institucional | 7,0% | 100,0 | ×1,00 — todos os indicadores com série estão nos 100 — estável | 100,0 | 57% | `████████████████████` |
| G Demografia e Migração | 10,0% | 44,0 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 44,0 | 85% | `█████████░░░░░░░░░░░` |
| H Liberdade Religiosa | 5,0% | — | ×1,00 — série de 5 anos em 0/1 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 58,7 | 70,0 | Não |  | Limiar: threshold fixo (emergente) |
| Reservas < 2 meses de importações | macro | 4,4 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 0,8 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | — | 40,0 | Não verificável |  | Sem dado válido |
| Conflito armado ativo | existencial | — | — | Não verificável |  | Evento não declarado |
| Default / debt distress | existencial | — | — | Não verificável |  | Evento não declarado e sem DSA |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 1,50 | 2025 | Observado | 25,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 36 777,26 | 2025 | Observado | 83,5 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Produção industrial (var. anual %) | 2,50 | 2025 | Derivado (substituição) | 83,4 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | — | — | Excluído | — | 15% | Sem dados |
| VA da manufatura (% PIB) | 3,96 | 2025 | Observado | 0,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 0,80 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 6,83 | 2025 | Derivado (método) | 100,0 | 10% | Banco Mundial WDI (PX.REX.REER); |REER / média dos 10 anos anteriores − 1| |
| Taxa de juros real ex-post (p.p.) | 3,74 | 2025 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| Crédito ao setor privado (% PIB) | 65,03 | 2025 | Observado | 100,0 | 15% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| NPLs (% crédito) | 15,83 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -10,46 | 2025 | Observado | 0,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 30,87 | 2025 | Observado | 100,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 4,25 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 58,70 | 2025 | Observado | 56,5 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | — | — | Excluído | — | 7% | Sem dados |
| Conta corrente (% PIB) | -14,40 | 2025 | Observado | 0,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 4,44 | 2025 | Observado | 48,1 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | — | — | Excluído | — | 10% | Sem dados |
| Serviço da dívida externa (% exportações) | — | — | Excluído | — | 13% | Sem dados |
| Basic Balance (CC + IED líquido, % PIB) | -12,84 | 2025 | Derivado (método) | 0,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 3,36 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| Concentração exportadora (HHI por produto) | — | — | Excluído | — | 8% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › Informalidade (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | — | — | Excluído | — | 20% × 20% | Sem dados |
| Gini + Pobreza + IDH-D › Gini (0–1) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | — | — | Excluído | — | 15% × 40% | Sem dados |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | 13,90 | 2024 | Observado | 100,0 | 15% × 60% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | 41,80 | 2023 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 93,92 | 2015 | Excluído | — | 10% × 60% | Fora da janela de idade (10 anos > 3) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | 8,48 | 2020 | Observado | 61,9 | 10% × 40% | Banco Mundial WDI (HD.HCI.LAYS) |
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
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 72,55 | 2025 | Derivado (método) | 100,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 98,61 | 2017 | Excluído | — | 20% × 34% | Fora da janela de idade (8 anos > 3) |
| Infraestrutura básica › Acesso a saneamento (%) | 94,95 | 2017 | Excluído | — | 20% × 33% | Fora da janela de idade (8 anos > 3) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 118,89 | 2023 | Observado | 100,0 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 76,88 | 2024 | Observado | 100,0 | 15% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | — | — | Excluído | — | 15% | Sem dados |

### F2. Qualidade Institucional

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governança (4 dimensões WGI) › WGI Voice & Accountability (percentil) | 69,31 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Governança (4 dimensões WGI) › WGI Political Stability (percentil) | 84,95 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governança (4 dimensões WGI) › WGI Regulatory Quality (percentil) | 74,51 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governança (4 dimensões WGI) › WGI Control of Corruption (percentil; ou CPI em percentil) | 64,08 | 2025 | Derivado (método) | 100,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Qualidade democrática (FH 0–100; V-Dem × 100) | — | — | Excluído | — | 31% | Sem dados |
| WGI Rule of Law (percentil) | 70,87 | 2025 | Derivado (método) | 100,0 | 25% | Banco Mundial WGI (GOV_WGI_RL.EST) |
| Liberdade de imprensa (posição RSF) | — | — | Excluído | — | 12% | Sem dados |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 1,53 | 2024 | Observado | 31,5 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 11,72 | 2025 | Observado | 32,6 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | 0,04 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdade Religiosa

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 100% | Sem dados |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
