# Myanmar — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

## Saída obrigatória

Estado indeterminado — reportam-se os dois resultados (4.9):

- Funcional: **Método: v7.9 · Classificação: Frágil (alerta geopolítico (Estado funcional)) · Score: 43,7/100 · Fit share: 66% · Vetos: 0 macro + 1 existencial · Incerteza: ±15 · Confiança: Média**
- Não funcional: **Método: v7.9 · Classificação: Frágil (Estado não funcional) · Score: 43,7/100 · Fit share: 66% · Vetos: 0 macro + 1 existencial · Incerteza: ±15 · Confiança: Alta**

- Classe central: Frágil; faixa Frágil a Intermédio — teto Moderado (governação: F2 < 35); teto Moderado (liberdades: H < 25)
- Classe central: Frágil; faixa Frágil a Frágil — teto Moderado (governação: F2 < 35); teto Moderado (liberdades: H < 25)
- Limites extremos: mínimo 32,0 · máximo 58,4 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 21,6 | ×1,00 — estável (+0,3 pontos) | 21,6 | 75% | `████░░░░░░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 0,0 | ×1,00 — série de 5 anos em 1/9 indicadores — ×1,00 declarado | 0,0 | 20% ⚠ Parcial | `░░░░░░░░░░░░░░░░░░░░` |
| C Fiscal | 13,0% | 46,9 | ×1,05 — melhorando (+22,4 pontos) | 49,2 | 75% | `██████████░░░░░░░░░░` |
| D Setor Externo | 16,0% | 99,5 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 99,5 | 68% | `████████████████████` |
| E Trabalho e Social | 16,0% | 36,3 | ×0,95 — deteriorando (-6,4 pontos) | 34,5 | 76% | `███████░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 46,2 | ×1,00 — estável (+4,2 pontos) | 46,2 | 83% | `█████████░░░░░░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 0,2 | ×0,95 — deteriorando (-13,0 pontos) | 0,2 | 100% | `░░░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 96,9 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 96,9 | 85% | `███████████████████░` |
| H Liberdades e direitos | 12,0% | 0,0 | ×0,95 — deteriorando (-17,6 pontos) | 0,0 | 90% | `░░░░░░░░░░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 51,9 | 55,0 | Não | ⚠ | Limiar: threshold fixo (fronteira) |
| Reservas < 2 meses de importações | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Inflação > 25% ou deflação persistente com recessão | macro | 21,1 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | 7,6 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | guerra | guerra (≥1.000 mortes/ano) ou controlo territorial | **Sim** |  |  |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | — | 10,0 | Não verificável |  | Sem dado válido |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | — | 20,0 | Não verificável |  | Sem dado válido |

Teste de funcionalidade do Estado (5.2): **indeterminado**

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | -2,00 | 2025 | Observado | 0,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 6 011,53 | 2025 | Observado | 41,5 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Produção industrial (var. anual %) | -2,37 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 44,95 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 25,10 | 2025 | Observado | 100,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 21,10 | 2025 | Observado | 0,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | 9,01 | 2020 | Excluído | — | 10% | Fora da janela de idade (5 anos > 2) |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | -0,38 | 2020 | Excluído | — | 20% | Fora da janela de idade (5 anos > 2) |
| Endividamento privado › Crédito ao setor privado (% PIB) | 28,98 | 2020 | Excluído | — | 15% × 60% | Fora da janela de idade (5 anos > 2) |
| Endividamento privado › Dívida das famílias (% PIB) | 0,95 | 2020 | Excluído | — | 15% × 40% | Fora da janela de idade (5 anos > 2) |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -2,56 | 2025 | Observado | 48,7 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 20,30 | 2025 | Observado | 53,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 11,72 | 2025 | Derivado (método) | 82,8 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 51,90 | 2025 | Observado | 15,5 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 6,30 | 2019 | Excluído | — | 10% | Fora da janela de idade (6 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | — | — | Excluído | — | 4% | Sem dados |
| Conta corrente (% PIB) | 1,80 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 3,29 | 2019 | Excluído | — | 13% | Fora da janela de idade (6 anos > 2) |
| Dívida externa (% PIB; líquida em P1/P3) | 13,55 | 2025 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 7,57 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | 4,11 | 2019 | Excluído | — | 8% | Fora da janela de idade (6 anos > 2) |
| Remessas (% PIB) | 3,40 | 2019 | Excluído | — | 5% | Fora da janela de idade (6 anos > 2) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 1,23 | 2024 | Derivado (método) | 100,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | -10,03 | 2024 | Observado | 100,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |
| Combustíveis (% das exportações de bens) | 21,50 | 2025 | Observado | 96,3 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |
| Dívida externa de curto prazo (% das reservas) | 0,48 | 2023 | Observado | 100,0 | 6% | Banco Mundial WDI (DT.DOD.DSTC.IR.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 3,05 | 2025 | Observado | 100,0 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › NEET (%) | 15,02 | 2020 | Observado | 66,5 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 62,89 | 2025 | Derivado (substituição) | 0,0 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada), por falta da taxa de informalidade |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,36 | 2025 | Triangulado | 86,0 | 15% × 40% | Imputação prudente: percentil 25 de 25 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2017) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 23,00 | 2025 | Triangulado | 0,0 | 15% × 40% | Imputação prudente: percentil 25 de 25 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2017) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | 38,32 | 2015 | Excluído | — | 15% × 10% | Fora da janela de idade (10 anos > 5) |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,48 | 2025 | Observado | 0,0 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 32,80 | 2024 | Observado | 28,8 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 71,13 | 2023 | Observado | 0,0 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 67,09 | 2024 | Projeção | 14,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 4,60 | 2024 | Observado | 76,7 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 71,00 | 2024 | Observado | 0,0 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 0,76 | 2019 | Observado | 0,0 | 15% × 10% | OMS via Banco Mundial (SH.MED.PHYS.ZS); Antigo (6 anos) |
| Educação › Matrícula no ensino superior (%) | 20,37 | 2018 | Excluído | — | 10% × 30% | Fora da janela de idade (7 anos > 3) |
| Educação › LAYS (anos; provisório) | 6,79 | 2020 | Observado | 19,7 | 10% × 20% | Banco Mundial WDI (HD.HCI.LAYS) |
| Educação › Anos esperados de escolaridade | 11,66 | 2025 | Observado | 33,2 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 105,36 | 2018 | Excluído | — | 10% × 20% | Fora da janela de idade (7 anos > 5) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 62,54 | 2024 | Derivado (método) | 12,7 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 2,89 | 2021 | Observado | 100,0 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | 16,00 | 2016 | Excluído | — | 5% | Fora da janela de idade (9 anos > 5) |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 10,00 | 2024 | Derivado (substituição) | 0,0 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 58,77 | 2025 | Observado | 29,2 | 5% × 35% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 61,88 | 2025 | Observado | 6,2 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 64,52 | 2024 | Derivado (substituição) | 48,4 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 3,43 | 2025 | Derivado (método) | 0,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 85,69 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 74,18 | 2024 | Observado | 97,7 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 80,40 | 2024 | Observado | 27,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 46,00 | 2024 | Observado | 0,0 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 114,33 | 2024 | Observado | 100,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 45,45 | 2020 | Excluído | — | 10% × 33% | Fora da janela de idade (5 anos > 3) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | -2,69 | 2025 | Derivado (método) | 0,0 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |
| Homicídios (por 100 mil habitantes) | 2,58 | 2023 | Observado | 90,4 | 10% | Banco Mundial WDI (VC.IHR.PSRC.P5) |
| Refugiados que fugiram do país (% da população) | 2,78 | 2025 | Derivado (método) | 80,2 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 2,43 | 2025 | Derivado (método) | 0,0 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 6,37 | 2025 | Derivado (método) | 0,0 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 9,71 | 2025 | Derivado (método) | 0,0 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 16,00 | 2024 | Observado | 1,7 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 3,88 | 2025 | Derivado (método) | 0,0 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 2,10 | 2024 | Projeção | 100,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 7,52 | 2025 | Projeção | 92,5 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,07 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 1,50 | 2025 | Observado | 0,0 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 4,00 | 2025 | Derivado (método) | 0,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 2,60 | 2025 | Observado | 0,0 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 1,49 | 2025 | Derivado (método) | 0,0 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 46,14 | 2021 | Derivado (substituição) | 0,0 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 33,00 | 2025 | Observado | 0,0 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
