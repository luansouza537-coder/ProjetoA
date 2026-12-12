# Nigeria — Análise de país (método v6.8)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

## Saída obrigatória

Estado indeterminado — reportam-se os dois resultados (4.9):

- Funcional: **Método: v6.8 · Classificação: Frágil (alerta geopolítico (Estado funcional)) · Score: 48,0/100 · Fit share: 65% · Vetos: 0 macro + 1 existencial · Incerteza: ±15 · Confiança: Média**
- Não funcional: **Método: v6.8 · Classificação: Frágil (Estado não funcional) · Score: 48,0/100 · Fit share: 65% · Vetos: 0 macro + 1 existencial · Incerteza: ±15 · Confiança: Alta**

- Classe central: Frágil; faixa Frágil a Intermédio — teto Moderado (instituições: F2 < 25)
- Classe central: Frágil; faixa Frágil a Frágil — teto Moderado (instituições: F2 < 25)
- Limites extremos: mínimo 32,5 · máximo 66,2 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 10,0% | 61,9 | ×1,05 — melhorando (+45,2 pontos) | 65,0 | 75% | `█████████████░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 14,2 | ×0,95 — deteriorando (-30,0 pontos) | 13,5 | 70% | `███░░░░░░░░░░░░░░░░░` |
| C Fiscal | 15,0% | 54,5 | ×1,05 — melhorando (+10,2 pontos) | 57,3 | 75% | `███████████░░░░░░░░░` |
| D Setor Externo | 18,0% | 77,8 | ×1,00 — estável (-2,6 pontos) | 77,8 | 75% | `████████████████░░░░` |
| E Trabalho e Social | 18,0% | 29,2 | ×1,00 — série de 5 anos em 5/18 indicadores — ×1,00 declarado | 29,2 | 59% | `██████░░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 23,1 | ×1,05 — melhorando (+8,8 pontos) | 24,2 | 60% | `█████░░░░░░░░░░░░░░░` |
| F2 Qualidade Institucional | 7,0% | 1,9 | ×1,00 — estável (+1,5 pontos) | 1,9 | 57% | `░░░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 58,8 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 58,8 | 85% | `████████████░░░░░░░░` |
| H Liberdade Religiosa | 5,0% | — | ×1,00 — série de 5 anos em 0/1 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 36,1 | 55,0 | Não |  | Limiar: threshold fixo (fronteira) |
| Reservas < 2 meses de importações | macro | 7,1 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 23,0 | 25,0 | Não | ⚠ |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | 19,3 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | guerra | guerra (≥1.000 mortes/ano) ou controlo territorial | **Sim** |  |  |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |

Teste de funcionalidade do Estado (5.2): **indeterminado**

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 4,00 | 2025 | Observado | 100,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 9 531,61 | 2025 | Observado | 52,2 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Produção industrial (var. anual %) | 4,57 | 2025 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 33,53 | 2025 | Observado | 21,6 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 8,26 | 2025 | Observado | 3,7 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 23,00 | 2025 | Observado | 0,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 33,72 | 2025 | Derivado (método) | 0,0 | 10% | Banco Mundial WDI (PX.REX.REER); |REER / média dos 10 anos anteriores − 1| |
| Taxa de juros real ex-post (p.p.) | 4,03 | 2025 | Derivado (substituição) | 99,2 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| Crédito ao setor privado (% PIB) | 13,21 | 2023 | Observado | 0,0 | 15% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| NPLs (% crédito) | 8,12 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | 0,81 | 2025 | Observado | 100,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 10,22 | 2025 | Observado | 0,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 25,10 | 2025 | Derivado (método) | 0,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 36,10 | 2025 | Observado | 94,5 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | — | — | Excluído | — | 7% | Sem dados |
| Conta corrente (% PIB) | 4,80 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 7,12 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 51,48 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 19,27 | 2025 | Observado | 57,3 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | 5,77 | 2025 | Derivado (método) | 100,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 7,84 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| Concentração exportadora (HHI por produto) | — | — | Excluído | — | 8% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | -83,08 | 2024 | Observado | 100,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 3,06 | 2025 | Observado | 100,0 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › Informalidade (%) | 66,48 | 2025 | Derivado (substituição) | 0,0 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada) em vez da informalidade |
| Desemprego + Informalidade + NEET › NEET (%) | 11,91 | 2024 | Observado | 87,3 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,34 | 2022 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.GINI) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 41,80 | 2022 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SI.POV.DDAY) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | 69,80 | 2024 | Observado | 0,0 | 15% × 60% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | 71,90 | 2023 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 9,74 | 2011 | Excluído | — | 10% × 60% | Fora da janela de idade (14 anos > 3) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | 5,04 | 2020 | Observado | 0,0 | 10% × 40% | Banco Mundial WDI (HD.HCI.LAYS) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| SIGI (género) | — | — | Excluído | — | 5% | Sem dados |
| IHR SPAR da OMS (substitui o GHS Index) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | 4,99 | 2021 | Excluído | — | 5% | Fora da janela de idade (4 anos > 3) |
| Casamento infantil (%) | 33,40 | 2024 | Observado | 0,0 | 5% | Banco Mundial WDI (SP.M18.2024.FE.ZS) |
| ITUC Global Rights Index (1–5+; 5+ = 5) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › PEFA (nota global) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 13,24 | 2025 | Derivado (método) | 0,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 82,25 | 2024 | Observado | 92,1 | 20% × 34% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 47,90 | 2024 | Observado | 22,6 | 20% × 33% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 62,50 | 2024 | Observado | 0,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 70,76 | 2024 | Observado | 2,5 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 41,21 | 2024 | Observado | 28,0 | 15% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 1,13 | 2025 | Derivado (método) | 56,3 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |

### F2. Qualidade Institucional

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governança (4 dimensões WGI) › WGI Voice & Accountability (percentil) | 34,16 | 2025 | Derivado (método) | 13,9 | 32% × 25% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Governança (4 dimensões WGI) › WGI Political Stability (percentil) | 7,28 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governança (4 dimensões WGI) › WGI Regulatory Quality (percentil) | 27,94 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governança (4 dimensões WGI) › WGI Control of Corruption (percentil; ou CPI em percentil) | 16,50 | 2025 | Derivado (método) | 0,0 | 32% × 25% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Qualidade democrática (FH 0–100; V-Dem × 100) | — | — | Excluído | — | 31% | Sem dados |
| WGI Rule of Law (percentil) | 22,33 | 2025 | Derivado (método) | 0,0 | 25% | Banco Mundial WGI (GOV_WGI_RL.EST) |
| Liberdade de imprensa (posição RSF) | — | — | Excluído | — | 12% | Sem dados |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 4,38 | 2024 | Observado | 0,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 3,07 | 2025 | Observado | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,01 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdade Religiosa

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 100% | Sem dados |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
