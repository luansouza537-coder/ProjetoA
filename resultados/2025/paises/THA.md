# Thailand — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: emergente

## Saída obrigatória

**Método: v7.9 · Classificação: Moderado · Score: 62,8/100 · Fit share: 83% · Vetos: 0 macro + 0 existencial · Incerteza: ±10 · Confiança: Média**

- Classe central: Moderado; faixa Intermédio a Moderado — teto Moderado (liberdades: H < 25)
- Limites extremos: mínimo 55,9 · máximo 66,9 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 70,8 | ×1,05 — melhorando (+28,4 pontos) | 74,3 | 95% | `███████████████░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 83,0 | ×0,95 — deteriorando (-10,4 pontos) | 78,8 | 80% | `████████████████░░░░` |
| C Fiscal | 13,0% | 66,5 | ×1,00 — estável (-2,8 pontos) | 66,5 | 83% | `█████████████░░░░░░░` |
| D Setor Externo | 16,0% | 87,5 | ×1,05 — melhorando (+7,5 pontos) | 91,9 | 100% | `██████████████████░░` |
| E Trabalho e Social | 16,0% | 71,5 | ×1,00 — estável (+1,5 pontos) | 71,5 | 88% | `██████████████░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 92,3 | ×1,05 — melhorando (+26,9 pontos) | 96,9 | 77% | `███████████████████░` |
| F2 Governação e Estado de direito | 7,0% | 42,2 | ×1,00 — estável (+0,6 pontos) | 42,2 | 100% | `████████░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 17,6 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 17,6 | 85% | `████░░░░░░░░░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 14,9 | ×1,05 — melhorando (+6,6 pontos) | 15,7 | 90% | `███░░░░░░░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 64,7 | 70,0 | Não | ⚠ | Limiar: threshold fixo (emergente) |
| Reservas < 2 meses de importações | macro | 8,1 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | -0,1 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | -1,2 | 2,0 | Não |  |  |
| Serviço da dívida/exportações > 40% | macro | 2,7 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | baixa_intensidade | guerra (≥1.000 mortes/ano) ou controlo territorial | Não | ⚠ | Conflito de baixa intensidade (UCDP 25–999): alerta qualitativo |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | -14,3 | 10,0 | Não |  |  |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | -17,1 | 20,0 | Não |  |  |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 2,40 | 2025 | Observado | 70,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 26 250,07 | 2025 | Observado | 75,7 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 22,66 | 2025 | Observado | 100,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 0,81 | 2025 | Derivado (substituição) | 26,9 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 28,56 | 2025 | Observado | 38,1 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 23,74 | 2025 | Observado | 100,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | -0,10 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | 5,91 | 2025 | Derivado (substituição) | 52,3 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| NPLs (% crédito) | 2,82 | 2024 | Observado | 100,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | -1,19 | 2025 | Derivado (método) | 100,0 | 20% | Banco Mundial WDI (PA.NUS.FCRF); Banco Mundial WDI (FI.RES.TOTL.CD); Pressão cambial: %Δ câmbio − w·%Δ reservas, em desvios-padrão face aos 10–20 anos anteriores |
| Endividamento privado › Crédito ao setor privado (% PIB) | 143,08 | 2025 | Observado | 46,1 | 15% × 60% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| Endividamento privado › Dívida das famílias (% PIB) | 86,72 | 2023 | Observado | 33,2 | 15% × 40% | FMI Global Debt Database (HH_LS) |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -0,57 | 2025 | Observado | 88,6 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 21,06 | 2025 | Observado | 60,6 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 5,47 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 64,70 | 2025 | Observado | 26,5 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 70,10 | 2020 | Excluído | — | 10% | Fora da janela de idade (5 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | 3,88 | 2025 | Observado | 100,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | 3,00 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 8,05 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 37,16 | 2025 | Derivado (substituição) | 64,2 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 2,66 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | 4,55 | 2025 | Derivado (método) | 100,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 2,06 | 2025 | Observado | 100,0 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 16,65 | 2024 | Derivado (método) | 100,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | 57,27 | 2024 | Observado | 0,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |
| Combustíveis (% das exportações de bens) | 2,37 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |
| Dívida externa de curto prazo (% das reservas) | 29,29 | 2024 | Observado | 100,0 | 6% | Banco Mundial WDI (DT.DOD.DSTC.IR.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 0,78 | 2025 | Observado | 100,0 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › NEET (%) | 12,41 | 2025 | Observado | 83,9 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 63,17 | 2024 | Observado | 0,0 | 20% × 40% | OIT (ILOSTAT) (EMP_NIFL_SEX_RT_A); Emprego informal em % do emprego total |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,33 | 2024 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.GINI) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 0,00 | 2024 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.DDAY) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | 0,49 | 2022 | Observado | 100,0 | 15% × 10% | PNUD/OPHI (Índice de Pobreza Multidimensional) via Our World in Data (share-multi-poverty); % da população em pobreza multidimensional (IPM global; só países em desenvolvimento) |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,68 | 2025 | Observado | 90,0 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 7,70 | 2024 | Observado | 100,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 9,93 | 2023 | Observado | 100,0 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 76,56 | 2024 | Projeção | 77,1 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 5,40 | 2024 | Observado | 67,8 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 93,00 | 2024 | Observado | 86,7 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 0,54 | 2021 | Observado | 0,0 | 15% × 10% | OMS via Banco Mundial (SH.MED.PHYS.ZS); Antigo (4 anos) |
| Educação › Matrícula no ensino superior (%) | 49,08 | 2025 | Observado | 96,3 | 10% × 30% | Banco Mundial WDI (SE.TER.ENRR) |
| Educação › LAYS (anos; provisório) | 8,68 | 2020 | Observado | 67,1 | 10% × 20% | Banco Mundial WDI (HD.HCI.LAYS) |
| Educação › Anos esperados de escolaridade | 14,56 | 2025 | Observado | 91,3 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 107,07 | 2025 | Observado | 100,0 | 10% × 20% | UNESCO via Banco Mundial (SE.PRM.CMPT.ZS); Taxa bruta de conclusão do ensino primário (pode passar de 100%) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 88,77 | 2024 | Derivado (método) | 100,0 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 16,59 | 2021 | Observado | 34,1 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | 17,00 | 2022 | Observado | 65,0 | 5% | Banco Mundial WDI (SP.M18.2024.FE.ZS) |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 6,70 | 2024 | Derivado (substituição) | 0,0 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 78,64 | 2025 | Observado | 95,5 | 5% × 35% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 78,12 | 2025 | Observado | 60,4 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 85,04 | 2024 | Derivado (substituição) | 100,0 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 61,27 | 2025 | Derivado (método) | 64,1 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 99,35 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 88,00 | 2024 | Observado | 84,4 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 160,64 | 2024 | Observado | 100,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 90,87 | 2024 | Observado | 100,0 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 2,80 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |
| Homicídios (por 100 mil habitantes) | 4,79 | 2011 | Excluído | — | 10% | Fora da janela de idade (14 anos > 5) |
| Refugiados que fugiram do país (% da população) | 0,00 | 2025 | Derivado (método) | 100,0 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 23,30 | 2025 | Derivado (método) | 16,6 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 59,80 | 2025 | Derivado (método) | 62,3 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 36,89 | 2025 | Derivado (método) | 33,6 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 34,00 | 2024 | Observado | 31,7 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 50,00 | 2025 | Derivado (método) | 50,0 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 1,20 | 2024 | Projeção | 0,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 16,02 | 2025 | Projeção | 0,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | 0,04 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 31,40 | 2025 | Observado | 3,5 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 33,00 | 2025 | Derivado (método) | 0,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 58,70 | 2025 | Observado | 24,9 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 37,62 | 2025 | Derivado (método) | 34,5 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 45,22 | 2021 | Derivado (substituição) | 0,0 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 68,80 | 2025 | Observado | 53,7 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
