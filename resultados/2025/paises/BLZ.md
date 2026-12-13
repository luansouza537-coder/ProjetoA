# Belize — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: FX

## Saída obrigatória

**Método: v7.9 · Classificação: Moderado · Score: 67,2/100 · Fit share: 72% · Vetos: 0 macro + 0 existencial · Incerteza: ±10 · Confiança: Média**

- Classe central: Moderado; faixa Moderado a Forte
- Limites extremos: mínimo 55,9 · máximo 72,8 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 64,1 | ×1,05 — melhorando (+34,8 pontos) | 67,3 | 95% | `█████████████░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 88,1 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 88,1 | 64% | `██████████████████░░` |
| C Fiscal | 13,0% | 73,0 | ×1,05 — melhorando (+34,3 pontos) | 76,7 | 75% | `███████████████░░░░░` |
| D Setor Externo | 16,0% | 62,9 | ×1,05 — melhorando (+11,5 pontos) | 66,0 | 91% | `█████████████░░░░░░░` |
| E Trabalho e Social | 16,0% | 54,2 | ×1,00 — estável (-4,4 pontos) | 54,2 | 77% | `███████████░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 48,7 | ×1,00 — estável (-0,9 pontos) | 48,7 | 87% | `██████████░░░░░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 47,6 | ×1,00 — estável (+4,2 pontos) | 47,6 | 90% | `██████████░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 100,0 | ×1,00 — todos os indicadores com série estão nos 100 — estável | 100,0 | 85% | `████████████████████` |
| H Liberdades e direitos | 12,0% | 58,6 | ×1,00 — série de 5 anos em 3/7 indicadores — ×1,00 declarado | 58,6 | 90% | `████████████░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 66,9 | 50,0 | Não | ⚠ | Limiar: threshold fixo (fx); variação 5 anos -35.7 p.p. |
| Reservas < 2 meses de importações | macro | 3,5 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 1,1 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | 7,7 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | nenhum | guerra (≥1.000 mortes/ano) ou controlo territorial | Não |  |  |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | -2,9 | 10,0 | Não |  |  |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | -12,0 | 20,0 | Não |  |  |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 2,60 | 2025 | Observado | 80,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 14 965,75 | 2025 | Observado | 62,7 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 21,13 | 2024 | Observado | 82,7 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 0,92 | 2025 | Derivado (substituição) | 30,6 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 16,13 | 2025 | Observado | 79,6 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 6,59 | 2024 | Observado | 0,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 1,10 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 0,82 | 2025 | Derivado (método) | 100,0 | 10% | Banco Mundial WDI (PX.REX.REER); |REER / média dos 10 anos anteriores − 1| |
| Taxa de juros real ex-post (p.p.) | 7,34 | 2025 | Derivado (substituição) | 16,4 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| NPLs (% crédito) | 3,14 | 2024 | Observado | 100,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |
| Endividamento privado › Crédito ao setor privado (% PIB) | 43,11 | 2025 | Observado | 100,0 | 15% × 60% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| Endividamento privado › Dívida das famílias (% PIB) | — | — | Excluído | — | 15% × 40% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | 1,30 | 2025 | Observado | 100,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 24,89 | 2025 | Observado | 98,9 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 9,38 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 66,90 | 2025 | Observado | 0,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 32,00 | 2021 | Excluído | — | 10% | Fora da janela de idade (4 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | 1,47 | 2024 | Observado | 100,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -2,80 | 2025 | Observado | 73,3 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 3,49 | 2025 | Observado | 16,4 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 50,88 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 7,67 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | -2,83 | 2025 | Derivado (método) | 0,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 3,72 | 2025 | Observado | 100,0 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 22,13 | 2024 | Derivado (método) | 100,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |
| Combustíveis (% das exportações de bens) | 0,01 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |
| Dívida externa de curto prazo (% das reservas) | 2,64 | 2024 | Observado | 100,0 | 6% | Banco Mundial WDI (DT.DOD.DSTC.IR.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 8,86 | 2025 | Observado | 22,9 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › NEET (%) | 22,25 | 2025 | Triangulado | 18,3 | 20% × 20% | Imputação prudente: percentil 25 de 12 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2019) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 29,84 | 2025 | Derivado (substituição) | 100,0 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada), por falta da taxa de informalidade |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,45 | 2025 | Triangulado | 0,0 | 15% × 40% | Imputação prudente: percentil 25 de 12 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2018) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 4,60 | 2025 | Triangulado | 67,5 | 15% × 40% | Imputação prudente: percentil 25 de 12 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2018) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | 4,30 | 2015 | Excluído | — | 15% × 10% | Fora da janela de idade (10 anos > 5) |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,57 | 2025 | Observado | 36,5 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 10,80 | 2024 | Observado | 100,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 26,78 | 2023 | Observado | 66,1 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 73,74 | 2024 | Projeção | 58,3 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 4,40 | 2024 | Observado | 78,9 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 84,00 | 2024 | Observado | 26,7 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 1,09 | 2018 | Excluído | — | 15% × 10% | Fora da janela de idade (7 anos > 6) |
| Educação › Matrícula no ensino superior (%) | 24,81 | 2024 | Observado | 0,0 | 10% × 30% | Banco Mundial WDI (SE.TER.ENRR) |
| Educação › LAYS (anos; provisório) | — | — | Excluído | — | 10% × 20% | Sem dados |
| Educação › Anos esperados de escolaridade | 12,28 | 2025 | Observado | 45,7 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 94,22 | 2024 | Observado | 96,9 | 10% × 20% | UNESCO via Banco Mundial (SE.PRM.CMPT.ZS); Taxa bruta de conclusão do ensino primário (pode passar de 100%) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 55,77 | 2024 | Derivado (método) | 0,0 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 4,18 | 2021 | Observado | 100,0 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | 33,50 | 2016 | Excluído | — | 5% | Fora da janela de idade (9 anos > 5) |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 0,53 | 2024 | Derivado (substituição) | 100,0 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 64,87 | 2025 | Observado | 49,6 | 5% × 35% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 80,00 | 2025 | Observado | 66,7 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 67,68 | 2024 | Derivado (substituição) | 58,9 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 40,69 | 2025 | Derivado (método) | 38,4 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 94,85 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 84,30 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 99,60 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 89,00 | 2024 | Observado | 86,7 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 67,17 | 2022 | Observado | 0,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 80,01 | 2024 | Observado | 100,0 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | -2,77 | 2025 | Derivado (método) | 0,0 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |
| Homicídios (por 100 mil habitantes) | 28,06 | 2022 | Observado | 0,0 | 10% | Banco Mundial WDI (VC.IHR.PSRC.P5) |
| Refugiados que fugiram do país (% da população) | 0,03 | 2025 | Derivado (método) | 100,0 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 73,30 | 2025 | Derivado (método) | 79,1 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 32,35 | 2025 | Derivado (método) | 27,9 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 51,94 | 2025 | Derivado (método) | 52,4 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | — | — | Excluído | — | 60% × 16% | Sem dados |
| WGI Rule of Law (percentil) | 40,78 | 2025 | Derivado (método) | 38,5 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 2,02 | 2024 | Projeção | 100,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 5,23 | 2025 | Projeção | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | 0,09 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 37,60 | 2025 | Triangulado | 19,0 | 25% | Imputação prudente: percentil 25 de 13 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 87,00 | 2025 | Derivado (método) | 100,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 70,60 | 2025 | Triangulado | 58,9 | 15% | Imputação prudente: percentil 25 de 13 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| WGI Voice & Accountability (percentil) | 56,93 | 2025 | Derivado (método) | 58,7 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 27,61 | 2021 | Derivado (substituição) | 69,6 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 72,20 | 2025 | Triangulado | 63,4 | 10% | Imputação prudente: percentil 25 de 13 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
