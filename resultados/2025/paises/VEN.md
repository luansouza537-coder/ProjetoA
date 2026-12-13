# Venezuela, RB — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

## Saída obrigatória

**Método: v7.9 · Classificação: Crítico (2+ vetos) · Score: 45,7/100 · Fit share: 59% · Vetos: 1 macro + 1 existencial · Incerteza: ±15 · Confiança: Alta**

- Classe central: Crítico; faixa Crítico a Crítico — teto Moderado (governação: F2 < 35); teto Moderado (liberdades: H < 25); teto Moderado (dados: fit share 59% < 65%)
- Limites extremos: mínimo 30,2 · máximo 65,1 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 66,7 | ×1,00 — série de 5 anos em 3/7 indicadores — ×1,00 declarado | 66,7 | 60% | `█████████████░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 0,0 | ×1,00 — série de 5 anos em 1/9 indicadores — ×1,00 declarado | 0,0 | 20% ⚠ Parcial | `░░░░░░░░░░░░░░░░░░░░` |
| C Fiscal | 13,0% | 33,0 | ×1,05 — melhorando (+41,6 pontos) | 34,6 | 61% | `███████░░░░░░░░░░░░░` |
| D Setor Externo | 16,0% | 89,3 | ×1,05 — melhorando (+61,0 pontos) | 90,5 | 46% ⚠ Parcial | `██████████████████░░` |
| E Trabalho e Social | 16,0% | 59,7 | ×1,00 — estável (+3,4 pontos) | 59,7 | 74% | `████████████░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 40,9 | ×1,05 — melhorando (+8,3 pontos) | 43,0 | 72% | `█████████░░░░░░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 0,2 | ×1,00 — estável (-0,2 pontos) | 0,2 | 100% | `░░░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 82,2 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 82,2 | 85% | `████████████████░░░░` |
| H Liberdades e direitos | 12,0% | 7,9 | ×1,00 — estável (+0,1 pontos) | 7,9 | 90% | `██░░░░░░░░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | — | — | Não verificável |  | Dívida pública sem dado válido |
| Reservas < 2 meses de importações | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Inflação > 25% ou deflação persistente com recessão | macro | 252,0 | 25,0 | **Sim** |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | — | 40,0 | Não verificável |  | Sem dado válido |
| Conflito armado ativo | existencial | nenhum | guerra (≥1.000 mortes/ano) ou controlo territorial | Não |  |  |
| Default / debt distress | existencial | default | incumprimento, atrasados, reestruturação ou DSA «em distress» | **Sim** |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | — | 10,0 | Não verificável |  | Sem dado válido |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | — | 20,0 | Não verificável |  | Sem dado válido |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 9,00 | 2025 | Observado | 100,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 21 282,64 | 2011 | Excluído | — | 15% | Fora da janela de idade (14 anos > 2) |
| FBKF (% PIB) | 4,58 | 2025 | Observado | 0,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | -5,84 | 2014 | Excluído | — | 10% | Fora da janela de idade (11 anos > 2) |
| Emprego na agricultura (% emprego) | 8,87 | 2025 | Observado | 100,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 0,00 | 2011 | Excluído | — | 10% | Fora da janela de idade (14 anos > 2) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 252,00 | 2025 | Observado | 0,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | 590,50 | 2016 | Excluído | — | 10% | Fora da janela de idade (9 anos > 2) |
| Taxa de juros real ex-post (p.p.) | -89,47 | 2017 | Excluído | — | 10% | Fora da janela de idade (8 anos > 2) |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | -0,25 | 2017 | Excluído | — | 20% | Fora da janela de idade (8 anos > 2) |
| Endividamento privado › Crédito ao setor privado (% PIB) | 27,47 | 2013 | Excluído | — | 15% × 60% | Fora da janela de idade (12 anos > 2) |
| Endividamento privado › Dívida das famílias (% PIB) | — | — | Excluído | — | 15% × 40% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -4,53 | 2025 | Observado | 9,4 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 16,53 | 2025 | Observado | 15,3 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 0,02 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 30,80 | 2019 | Excluído | — | 10% | Fora da janela de idade (6 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | 4,79 | 2025 | Observado | 100,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | 0,60 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 3,65 | 2016 | Excluído | — | 13% | Fora da janela de idade (9 anos > 2) |
| Dívida externa (% PIB; líquida em P1/P3) | — | — | Excluído | — | 10% | Sem dados |
| Serviço da dívida externa (% exportações) | — | — | Excluído | — | 13% | Sem dados |
| Basic Balance (CC + IED líquido, % PIB) | -0,20 | 2025 | Derivado (método) | 89,9 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 4,32 | 2025 | Observado | 100,0 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 44,26 | 2024 | Derivado (método) | 52,5 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | -100,59 | 2024 | Observado | 100,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |
| Combustíveis (% das exportações de bens) | 97,68 | 2013 | Excluído | — | 8% | Fora da janela de idade (12 anos > 2) |
| Dívida externa de curto prazo (% das reservas) | — | — | Excluído | — | 6% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 5,31 | 2025 | Observado | 93,9 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › NEET (%) | 37,13 | 2020 | Observado | 0,0 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 37,30 | 2025 | Derivado (substituição) | 75,7 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada), por falta da taxa de informalidade |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,36 | 2025 | Triangulado | 86,0 | 15% × 40% | Imputação prudente: percentil 25 de 25 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2006) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 23,00 | 2025 | Triangulado | 0,0 | 15% × 40% | Imputação prudente: percentil 25 de 25 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2006) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,61 | 2025 | Observado | 57,5 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 21,20 | 2024 | Observado | 75,2 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 29,69 | 2023 | Observado | 51,6 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 72,67 | 2024 | Projeção | 51,2 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 5,30 | 2024 | Observado | 68,9 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5; Aviso: números oficiais com quedas muito rápidas que fontes independentes não confirmam |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 71,00 | 2024 | Observado | 0,0 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 1,66 | 2017 | Excluído | — | 15% × 10% | Fora da janela de idade (8 anos > 6) |
| Educação › Matrícula no ensino superior (%) | 78,27 | 2009 | Excluído | — | 10% × 30% | Fora da janela de idade (16 anos > 3) |
| Educação › LAYS (anos; provisório) | — | — | Excluído | — | 10% × 20% | Sem dados |
| Educação › Anos esperados de escolaridade | 13,65 | 2025 | Observado | 73,0 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 103,04 | 2024 | Observado | 100,0 | 10% × 20% | UNESCO via Banco Mundial (SE.PRM.CMPT.ZS); Taxa bruta de conclusão do ensino primário (pode passar de 100%) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 73,92 | 2024 | Derivado (método) | 69,6 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 8,63 | 2021 | Observado | 100,0 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | — | — | Excluído | — | 5% | Sem dados |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 8,91 | 2024 | Derivado (substituição) | 0,0 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 54,94 | 2025 | Observado | 16,5 | 5% × 35% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 85,00 | 2025 | Observado | 83,3 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 39,46 | 2024 | Derivado (substituição) | 0,0 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 6,37 | 2025 | Derivado (método) | 0,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 93,33 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 98,40 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 92,00 | 2024 | Observado | 93,3 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 71,01 | 2024 | Observado | 3,4 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 76,68 | 2024 | Observado | 100,0 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | — | — | Excluído | — | 15% | Sem dados |
| Homicídios (por 100 mil habitantes) | 12,65 | 2022 | Observado | 11,8 | 10% | Banco Mundial WDI (VC.IHR.PSRC.P5); Aviso: números oficiais com quedas muito rápidas que fontes independentes não confirmam |
| Refugiados que fugiram do país (% da população) | 1,46 | 2025 | Derivado (método) | 94,9 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 10,68 | 2025 | Derivado (método) | 0,8 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 0,98 | 2025 | Derivado (método) | 0,0 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 3,40 | 2025 | Derivado (método) | 0,0 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 10,00 | 2024 | Observado | 0,0 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 0,00 | 2025 | Derivado (método) | 0,0 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 2,08 | 2024 | Projeção | 100,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 10,02 | 2025 | Projeção | 56,9 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,35 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 4,20 | 2025 | Observado | 0,0 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 13,00 | 2025 | Derivado (método) | 0,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 14,80 | 2025 | Observado | 0,0 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 4,95 | 2025 | Derivado (método) | 0,0 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 47,60 | 2021 | Derivado (substituição) | 0,0 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 74,80 | 2025 | Observado | 70,9 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
