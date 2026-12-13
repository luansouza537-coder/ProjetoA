# Niger — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P2 · Grupo de dívida: uniao_monetaria

## Saída obrigatória

**Método: v7.9 · Classificação: Intermédio · Score: 48,2/100 · Fit share: 77% · Vetos: 0 macro + 0 existencial · Incerteza: ±10 · Confiança: Baixa**

- Classe central: Intermédio; faixa Frágil a Moderado — teto Moderado (governação: F2 < 35)
- Limites extremos: mínimo 40,5 · máximo 58,3 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 56,3 | ×1,05 — melhorando (+16,3 pontos) | 59,1 | 95% | `████████████░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 57,1 | ×1,00 — série de 5 anos em 2/6 indicadores — ×1,00 declarado | 56,9 | 48% ⚠ Parcial | `███████████░░░░░░░░░` |
| C Fiscal | 13,0% | 59,9 | ×1,00 — estável (-3,8 pontos) | 59,9 | 75% | `████████████░░░░░░░░` |
| D Setor Externo | 16,0% | 68,1 | ×1,05 — melhorando (+8,9 pontos) | 71,5 | 92% | `██████████████░░░░░░` |
| E Trabalho e Social | 16,0% | 36,0 | ×1,00 — estável (+3,8 pontos) | 36,0 | 79% | `███████░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 39,7 | ×1,05 — melhorando (+16,0 pontos) | 41,7 | 77% | `████████░░░░░░░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 11,5 | ×0,95 — deteriorando (-5,4 pontos) | 10,9 | 100% | `██░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 58,8 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 58,8 | 85% | `████████████░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 27,8 | ×0,95 — deteriorando (-18,1 pontos) | 26,4 | 90% | `█████░░░░░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 45,5 | 70,0 | Não |  | Limiar: threshold fixo (uniao_monetaria) |
| Reservas < 2 meses de importações | macro | — | — | Não aplicável |  | Não aplicável pelo perfil |
| Inflação > 25% ou deflação persistente com recessão | macro | -4,7 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | — | Não aplicável |  | Não aplicável pelo perfil |
| Serviço da dívida/exportações > 40% | macro | 10,9 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | baixa_intensidade | guerra (≥1.000 mortes/ano) ou controlo territorial | Não | ⚠ | Conflito de baixa intensidade (UCDP 25–999): alerta qualitativo |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | -2,7 | 10,0 | Não |  |  |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | -2,2 | 20,0 | Não |  |  |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 6,90 | 2025 | Observado | 100,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 2 177,25 | 2025 | Observado | 18,0 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 20,94 | 2025 | Observado | 78,8 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 8,50 | 2025 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 72,99 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 6,99 | 2024 | Observado | 0,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | -4,70 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH); Aviso: deflação de 4,7% (FMI WEO) a seguir a 9% em 2024; a confirmar com o instituto de estatística do Níger |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Taxa de juros real ex-post (p.p.) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | — | — | Não aplicável | — | 20% | Não aplicável pelo perfil |
| Endividamento privado › Crédito ao setor privado (% PIB) | 9,57 | 2025 | Observado | 0,0 | 15% × 60% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| Endividamento privado › Dívida das famílias (% PIB) | — | — | Excluído | — | 15% × 40% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -1,17 | 2025 | Observado | 76,7 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 12,65 | 2025 | Observado | 0,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 13,79 | 2025 | Derivado (método) | 62,1 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 45,50 | 2025 | Observado | 100,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 20,60 | 2015 | Excluído | — | 10% | Fora da janela de idade (10 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -2,38 | 2025 | Observado | 52,4 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -3,70 | 2025 | Observado | 43,3 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | — | — | Não aplicável | — | 13% | Não aplicável pelo perfil |
| Dívida externa (% PIB; líquida em P1/P3) | 30,11 | 2025 | Derivado (substituição) | 99,5 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 10,85 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | -1,99 | 2024 | Derivado (método) | 0,5 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 3,30 | 2024 | Observado | 100,0 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 16,15 | 2024 | Derivado (método) | 100,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | -26,85 | 2024 | Observado | 100,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |
| Combustíveis (% das exportações de bens) | 87,99 | 2024 | Observado | 0,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN); Aviso: 88% em 2024 contra 18–33% antes; coincide com o início da exportação de crude pelo oleoduto do Benim, mas o salto está por confirmar |
| Dívida externa de curto prazo (% das reservas) | — | — | Excluído | — | 6% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 0,39 | 2025 | Observado | 100,0 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › NEET (%) | 15,66 | 2022 | Observado | 62,3 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 83,73 | 2025 | Derivado (substituição) | 0,0 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada), por falta da taxa de informalidade |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,33 | 2021 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.GINI) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 60,50 | 2021 | Observado | 0,0 | 15% × 40% | Banco Mundial WDI (SI.POV.DDAY) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | 79,89 | 2021 | Observado | 0,0 | 15% × 10% | PNUD/OPHI (Índice de Pobreza Multidimensional) via Our World in Data (share-multi-poverty); % da população em pobreza multidimensional (IPM global; só países em desenvolvimento) |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,30 | 2025 | Observado | 0,0 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 65,60 | 2024 | Observado | 0,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 51,48 | 2023 | Observado | 0,0 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 61,43 | 2024 | Projeção | 0,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 12,90 | 2024 | Observado | 13,1 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 81,00 | 2024 | Observado | 6,7 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 0,04 | 2023 | Observado | 0,0 | 15% × 10% | OMS via Banco Mundial (SH.MED.PHYS.ZS) |
| Educação › Matrícula no ensino superior (%) | 4,15 | 2019 | Excluído | — | 10% × 30% | Fora da janela de idade (6 anos > 3) |
| Educação › LAYS (anos; provisório) | 2,68 | 2020 | Observado | 0,0 | 10% × 20% | Banco Mundial WDI (HD.HCI.LAYS) |
| Educação › Anos esperados de escolaridade | 9,25 | 2025 | Observado | 0,0 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 40,76 | 2024 | Observado | 0,0 | 10% × 20% | UNESCO via Banco Mundial (SE.PRM.CMPT.ZS); Taxa bruta de conclusão do ensino primário (pode passar de 100%) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 53,23 | 2024 | Derivado (método) | 0,0 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 4,48 | 2021 | Observado | 100,0 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | 76,30 | 2012 | Excluído | — | 5% | Fora da janela de idade (13 anos > 5) |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 1,65 | 2024 | Derivado (substituição) | 83,8 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 84,13 | 2025 | Observado | 100,0 | 5% × 35% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 53,75 | 2025 | Observado | 0,0 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 70,47 | 2024 | Derivado (substituição) | 68,2 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 15,69 | 2025 | Derivado (método) | 7,1 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 53,43 | 2024 | Observado | 9,8 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 16,34 | 2024 | Observado | 0,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 21,30 | 2024 | Observado | 0,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 6,00 | 2024 | Observado | 0,0 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 60,59 | 2024 | Observado | 0,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 15,56 | 2024 | Observado | 0,0 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 2,68 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |
| Homicídios (por 100 mil habitantes) | 4,42 | 2012 | Excluído | — | 10% | Fora da janela de idade (13 anos > 5) |
| Refugiados que fugiram do país (% da população) | 0,31 | 2025 | Derivado (método) | 100,0 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 6,80 | 2025 | Derivado (método) | 0,0 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 22,06 | 2025 | Derivado (método) | 15,1 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 27,18 | 2025 | Derivado (método) | 21,5 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 34,00 | 2024 | Observado | 31,7 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 16,50 | 2025 | Derivado (método) | 8,1 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 5,93 | 2024 | Projeção | 0,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 2,62 | 2025 | Projeção | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,03 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 17,70 | 2025 | Observado | 0,0 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 27,00 | 2025 | Derivado (método) | 0,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 75,60 | 2025 | Observado | 73,1 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 21,78 | 2025 | Derivado (método) | 14,7 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 28,44 | 2021 | Derivado (substituição) | 66,2 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 70,90 | 2025 | Observado | 59,7 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
