# Zambia — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

## Saída obrigatória

**Método: v7.9 · Classificação: Intermédio · Score: 49,0/100 · Fit share: 80% · Vetos: 0 macro + 0 existencial · Incerteza: ±10 · Confiança: Baixa**

- Classe central: Intermédio; faixa Frágil a Moderado
- Limites extremos: mínimo 42,7 · máximo 56,6 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 62,8 | ×1,05 — melhorando (+28,0 pontos) | 65,9 | 95% | `█████████████░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 56,2 | ×1,05 — melhorando (+40,6 pontos) | 59,1 | 74% | `████████████░░░░░░░░` |
| C Fiscal | 13,0% | 56,0 | ×1,05 — melhorando (+36,8 pontos) | 58,8 | 75% | `████████████░░░░░░░░` |
| D Setor Externo | 16,0% | 55,5 | ×0,95 — deteriorando (-11,4 pontos) | 52,7 | 100% | `███████████░░░░░░░░░` |
| E Trabalho e Social | 16,0% | 31,2 | ×1,00 — estável (-1,2 pontos) | 31,2 | 82% | `██████░░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 31,8 | ×1,05 — melhorando (+7,9 pontos) | 33,4 | 77% | `███████░░░░░░░░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 34,3 | ×1,05 — melhorando (+8,3 pontos) | 36,1 | 100% | `███████░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 58,8 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 58,8 | 85% | `████████████░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 42,4 | ×1,05 — melhorando (+11,2 pontos) | 44,5 | 90% | `█████████░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 100,6 | 55,0 | Não | ⚠ | Limiar: threshold fixo (fronteira); variação 5 anos -39.4 p.p. |
| Reservas < 2 meses de importações | macro | 3,3 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 13,9 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | 0,6 | 2,0 | Não |  |  |
| Serviço da dívida/exportações > 40% | macro | 19,5 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | nenhum | guerra (≥1.000 mortes/ano) ou controlo territorial | Não |  |  |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | 2,5 | 10,0 | Não |  |  |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | 4,0 | 20,0 | Não |  |  |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 3,80 | 2025 | Observado | 100,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 4 379,26 | 2025 | Observado | 34,2 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 21,60 | 2024 | Observado | 92,1 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 5,21 | 2025 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 54,53 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 8,75 | 2025 | Observado | 10,7 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 13,90 | 2025 | Observado | 0,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 1,75 | 2025 | Derivado (método) | 100,0 | 10% | Banco Mundial WDI (PX.REX.REER); |REER / média dos 10 anos anteriores − 1| |
| Taxa de juros real ex-post (p.p.) | -3,89 | 2020 | Excluído | — | 10% | Fora da janela de idade (5 anos > 2) |
| NPLs (% crédito) | 2,77 | 2025 | Observado | 100,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | 0,64 | 2024 | Derivado (método) | 100,0 | 20% | Banco Mundial WDI (PA.NUS.FCRF); Banco Mundial WDI (FI.RES.TOTL.CD); Pressão cambial: %Δ câmbio − w·%Δ reservas, em desvios-padrão face aos 10–20 anos anteriores |
| Endividamento privado › Crédito ao setor privado (% PIB) | 19,18 | 2025 | Observado | 0,0 | 15% × 60% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| Endividamento privado › Dívida das famílias (% PIB) | — | — | Excluído | — | 15% × 40% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | 3,06 | 2025 | Observado | 100,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 25,89 | 2025 | Observado | 100,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 26,63 | 2025 | Derivado (método) | 0,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 100,60 | 2025 | Observado | 0,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 30,30 | 2021 | Excluído | — | 10% | Fora da janela de idade (4 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | 7,43 | 2024 | Observado | 100,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -5,50 | 2025 | Observado | 0,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 3,29 | 2024 | Observado | 9,8 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 108,82 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 19,47 | 2025 | Observado | 55,3 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | -0,14 | 2025 | Derivado (método) | 93,1 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 1,40 | 2025 | Observado | 100,0 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 21,00 | 2024 | Derivado (método) | 100,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | 12,66 | 2024 | Observado | 100,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |
| Combustíveis (% das exportações de bens) | 2,72 | 2024 | Observado | 100,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |
| Dívida externa de curto prazo (% das reservas) | 68,28 | 2024 | Observado | 45,3 | 6% | Banco Mundial WDI (DT.DOD.DSTC.IR.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 5,92 | 2025 | Observado | 81,6 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › NEET (%) | 26,69 | 2024 | Observado | 0,0 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 82,73 | 2024 | Observado | 0,0 | 20% × 40% | OIT (ILOSTAT) (EMP_NIFL_SEX_RT_A); Emprego informal em % do emprego total |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,52 | 2022 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SI.POV.GINI) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 71,70 | 2022 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SI.POV.DDAY) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | 43,08 | 2024 | Observado | 0,0 | 15% × 10% | PNUD/OPHI (Índice de Pobreza Multidimensional) via Our World in Data (share-multi-poverty); % da população em pobreza multidimensional (IPM global; só países em desenvolvimento) |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,38 | 2025 | Observado | 0,0 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 34,60 | 2024 | Observado | 21,6 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 10,29 | 2023 | Observado | 100,0 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 66,53 | 2024 | Projeção | 10,2 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 41,00 | 2024 | Observado | 0,0 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 88,00 | 2024 | Observado | 53,3 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 0,32 | 2022 | Observado | 0,0 | 15% × 10% | OMS via Banco Mundial (SH.MED.PHYS.ZS) |
| Educação › Matrícula no ensino superior (%) | 3,96 | 2012 | Excluído | — | 10% × 30% | Fora da janela de idade (13 anos > 3) |
| Educação › LAYS (anos; provisório) | 5,04 | 2020 | Observado | 0,0 | 10% × 20% | Banco Mundial WDI (HD.HCI.LAYS) |
| Educação › Anos esperados de escolaridade | 11,03 | 2025 | Observado | 20,5 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 81,83 | 2013 | Excluído | — | 10% × 20% | Fora da janela de idade (12 anos > 5) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 57,15 | 2024 | Derivado (método) | 0,0 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 7,13 | 2021 | Observado | 100,0 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | 23,90 | 2024 | Observado | 30,5 | 5% | Banco Mundial WDI (SP.M18.2024.FE.ZS) |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 2,21 | 2024 | Derivado (substituição) | 69,8 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 83,44 | 2025 | Observado | 100,0 | 5% × 35% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 83,75 | 2025 | Observado | 79,2 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 64,17 | 2024 | Derivado (substituição) | 47,2 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 33,82 | 2025 | Derivado (método) | 29,8 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 73,41 | 2024 | Observado | 66,9 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 37,48 | 2024 | Observado | 0,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 53,60 | 2024 | Observado | 0,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 10,00 | 2024 | Observado | 0,0 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 108,70 | 2024 | Observado | 100,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 17,10 | 2024 | Observado | 0,0 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 0,06 | 2025 | Derivado (método) | 3,1 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |
| Homicídios (por 100 mil habitantes) | 5,20 | 2015 | Excluído | — | 10% | Fora da janela de idade (10 anos > 5) |
| Refugiados que fugiram do país (% da população) | 0,00 | 2025 | Derivado (método) | 100,0 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 41,75 | 2025 | Derivado (método) | 39,7 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 35,78 | 2025 | Derivado (método) | 32,2 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 37,86 | 2025 | Derivado (método) | 34,8 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 39,00 | 2024 | Observado | 40,0 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 34,95 | 2025 | Derivado (método) | 31,2 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 4,04 | 2024 | Projeção | 0,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 2,00 | 2025 | Projeção | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | 0,03 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 37,50 | 2025 | Observado | 18,8 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 53,00 | 2025 | Derivado (método) | 32,5 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 77,80 | 2025 | Observado | 79,4 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 42,08 | 2025 | Derivado (método) | 40,1 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 38,21 | 2021 | Derivado (substituição) | 27,2 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 79,10 | 2025 | Observado | 83,1 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
