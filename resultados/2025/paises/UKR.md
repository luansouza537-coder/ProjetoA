# Ukraine — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: FX

## Saída obrigatória

**Método: v7.9 · Classificação: Crítico (2+ vetos) · Score: 43,7/100 · Fit share: 79% · Vetos: 1 macro + 2 existencial · Incerteza: ±10 · Confiança: Alta**

- Classe central: Crítico; faixa Crítico a Crítico — teto Moderado (governação: F2 < 35)
- Limites extremos: mínimo 37,4 · máximo 51,3 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 37,7 | ×1,05 — melhorando (+13,3 pontos) | 39,5 | 80% | `████████░░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 49,5 | ×0,95 — deteriorando (-38,8 pontos) | 47,1 | 90% | `█████████░░░░░░░░░░░` |
| C Fiscal | 13,0% | 44,0 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 44,0 | 83% | `█████████░░░░░░░░░░░` |
| D Setor Externo | 16,0% | 48,6 | ×0,95 — deteriorando (-15,6 pontos) | 46,2 | 100% | `█████████░░░░░░░░░░░` |
| E Trabalho e Social | 16,0% | 76,0 | ×1,00 — estável (+2,7 pontos) | 76,0 | 72% | `███████████████░░░░░` |
| F1 Capacidade Estatal | 7,0% | 71,1 | ×0,95 — deteriorando (-32,9 pontos) | 67,5 | 72% | `██████████████░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 28,2 | ×1,05 — melhorando (+7,0 pontos) | 29,6 | 100% | `██████░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 14,2 | ×0,95 — deteriorando (-6,6 pontos) | 13,5 | 85% | `███░░░░░░░░░░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 27,9 | ×0,95 — deteriorando (-23,5 pontos) | 26,5 | 90% | `█████░░░░░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 107,1 | 50,0 | **Sim** |  | Limiar: threshold fixo (fx); variação 5 anos +46.6 p.p. |
| Reservas < 2 meses de importações | macro | 5,8 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 12,7 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | -0,6 | 2,0 | Não |  |  |
| Serviço da dívida/exportações > 40% | macro | 16,5 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | guerra | guerra (≥1.000 mortes/ano) ou controlo territorial | **Sim** |  |  |
| Default / debt distress | existencial | default | incumprimento, atrasados, reestruturação ou DSA «em distress» | **Sim** |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | -9,2 | 10,0 | Não |  |  |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | -11,8 | 20,0 | Não |  |  |

Teste de funcionalidade do Estado (5.2): **indeterminado**

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 1,80 | 2025 | Observado | 40,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 18 904,98 | 2025 | Observado | 68,1 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 19,36 | 2025 | Observado | 47,3 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | -0,48 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 14,12 | 2021 | Excluído | — | 15% | Fora da janela de idade (4 anos > 2) |
| VA da manufatura (% PIB) | 8,32 | 2025 | Observado | 4,6 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 12,70 | 2025 | Observado | 0,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 3,85 | 2025 | Derivado (método) | 100,0 | 10% | Banco Mundial WDI (PX.REX.REER); |REER / média dos 10 anos anteriores − 1| |
| Taxa de juros real ex-post (p.p.) | 4,57 | 2025 | Derivado (substituição) | 85,9 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| NPLs (% crédito) | 13,92 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | -0,62 | 2025 | Derivado (método) | 100,0 | 20% | Banco Mundial WDI (PA.NUS.FCRF); Banco Mundial WDI (FI.RES.TOTL.CD); Pressão cambial: %Δ câmbio − w·%Δ reservas, em desvios-padrão face aos 10–20 anos anteriores |
| Endividamento privado › Crédito ao setor privado (% PIB) | 16,42 | 2025 | Observado | 0,0 | 15% × 60% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| Endividamento privado › Dívida das famílias (% PIB) | 3,62 | 2023 | Observado | 100,0 | 15% × 40% | FMI Global Debt Database (HH_LS) |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -13,59 | 2025 | Observado | 0,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 56,60 | 2025 | Observado | 100,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 7,06 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 107,10 | 2025 | Observado | 0,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 73,00 | 2019 | Excluído | — | 10% | Fora da janela de idade (6 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -26,51 | 2025 | Observado | 0,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -16,00 | 2025 | Observado | 0,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 5,79 | 2025 | Observado | 93,0 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 117,81 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 16,52 | 2025 | Observado | 0,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | -15,19 | 2025 | Derivado (método) | 0,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 4,61 | 2025 | Observado | 100,0 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 0,64 | 2024 | Derivado (método) | 100,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | 23,23 | 2024 | Observado | 89,2 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |
| Combustíveis (% das exportações de bens) | 0,48 | 2024 | Observado | 100,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |
| Dívida externa de curto prazo (% das reservas) | 41,86 | 2024 | Observado | 83,1 | 6% | Banco Mundial WDI (DT.DOD.DSTC.IR.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 9,83 | 2021 | Excluído | — | 20% × 40% | Fora da janela de idade (4 anos > 2) |
| Desemprego + Informalidade + NEET › NEET (%) | 21,03 | 2025 | Triangulado | 26,5 | 20% × 20% | Imputação prudente: percentil 25 de 11 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2017) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 19,02 | 2021 | Derivado (substituição) | 100,0 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada), por falta da taxa de informalidade |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,26 | 2020 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.GINI) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 0,00 | 2020 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.DDAY) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,73 | 2025 | Observado | 100,0 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 7,60 | 2024 | Observado | 100,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 45,29 | 2021 | Observado | 0,0 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 74,69 | 2024 | Projeção | 64,6 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 10,80 | 2024 | Observado | 26,2 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 91,00 | 2024 | Observado | 73,3 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 3,53 | 2023 | Observado | 100,0 | 15% × 10% | OMS via Banco Mundial (SH.MED.PHYS.ZS) |
| Educação › Matrícula no ensino superior (%) | 87,19 | 2024 | Observado | 100,0 | 10% × 30% | Banco Mundial WDI (SE.TER.ENRR) |
| Educação › LAYS (anos; provisório) | 9,87 | 2020 | Observado | 96,9 | 10% × 20% | Banco Mundial WDI (HD.HCI.LAYS) |
| Educação › Anos esperados de escolaridade | 13,99 | 2025 | Observado | 79,7 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 94,57 | 2024 | Observado | 98,3 | 10% × 20% | UNESCO via Banco Mundial (SE.PRM.CMPT.ZS); Taxa bruta de conclusão do ensino primário (pode passar de 100%) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 74,31 | 2024 | Derivado (método) | 71,5 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 21,21 | 2021 | Observado | 0,0 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | 9,10 | 2012 | Excluído | — | 5% | Fora da janela de idade (13 anos > 5) |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 1,43 | 2024 | Derivado (substituição) | 89,2 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 73,44 | 2025 | Triangulado | 78,1 | 5% × 35% | Imputação prudente: percentil 25 de 13 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2021) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 85,00 | 2025 | Observado | 83,3 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 76,00 | 2024 | Derivado (substituição) | 86,7 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 27,45 | 2025 | Derivado (método) | 21,8 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 93,48 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 97,73 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 97,00 | 2024 | Observado | 100,0 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 133,38 | 2023 | Observado | 100,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 82,47 | 2024 | Observado | 100,0 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 5,44 | 2021 | Excluído | — | 15% | Fora da janela de idade (4 anos > 2) |
| Homicídios (por 100 mil habitantes) | 3,78 | 2021 | Observado | 70,4 | 10% | Banco Mundial WDI (VC.IHR.PSRC.P5) |
| Refugiados que fugiram do país (% da população) | 13,40 | 2025 | Derivado (método) | 0,0 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 32,52 | 2025 | Derivado (método) | 28,2 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 42,65 | 2025 | Derivado (método) | 40,8 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 30,10 | 2025 | Derivado (método) | 25,1 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 35,00 | 2024 | Observado | 33,3 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 27,18 | 2025 | Derivado (método) | 21,5 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 0,99 | 2024 | Projeção | 0,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 18,97 | 2025 | Projeção | 0,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,80 | 2023 | Derivado (método) | 80,3 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024); Valores de 2024–2025 anulados na revisão de dados: projeção da ONU (WPP 2024) de regresso maciço de refugiados (+3 a +4% da população por ano) que não aconteceu |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 24,00 | 2025 | Observado | 0,0 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 51,00 | 2025 | Derivado (método) | 27,5 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 41,80 | 2025 | Observado | 0,0 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 48,51 | 2025 | Derivado (método) | 48,1 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 32,96 | 2021 | Derivado (substituição) | 48,2 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 88,80 | 2025 | Observado | 100,0 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
