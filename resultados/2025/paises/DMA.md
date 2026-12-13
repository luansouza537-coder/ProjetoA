# Dominica — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P2 · Grupo de dívida: emergente

## Saída obrigatória

**Método: v7.9 · Classificação: Frágil (alerta geopolítico (Estado funcional)) · Score: 50,4/100 · Fit share: 65% · Vetos: 0 macro + 1 existencial · Incerteza: ±15 · Confiança: Média**

- Classe central: Frágil; faixa Frágil a Intermédio — teto Moderado (dados: fit share 65% < 65%)
- Limites extremos: mínimo 38,6 · máximo 61,9 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 76,4 | ×1,05 — melhorando (+52,7 pontos) | 80,2 | 60% | `████████████████░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 67,1 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 67,1 | 73% | `█████████████░░░░░░░` |
| C Fiscal | 13,0% | 73,3 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 73,3 | 75% | `███████████████░░░░░` |
| D Setor Externo | 16,0% | 19,1 | ×1,00 — estável (+0,0 pontos) | 19,1 | 85% | `████░░░░░░░░░░░░░░░░` |
| E Trabalho e Social | 16,0% | 38,4 | ×1,00 — série de 5 anos em 9/26 indicadores — ×1,00 declarado | 38,4 | 61% | `████████░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 54,2 | ×0,95 — deteriorando (-5,9 pontos) | 51,5 | 67% | `██████████░░░░░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 71,5 | ×1,00 — estável (-2,9 pontos) | 71,5 | 100% | `██████████████░░░░░░` |
| G Demografia e Migração | 10,0% | 30,6 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 30,6 | 85% | `██████░░░░░░░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 55,2 | ×1,00 — série de 5 anos em 2/7 indicadores — ×1,00 declarado | 55,2 | 90% | `███████████░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 99,9 | 70,0 | Não | ⚠ | Limiar: threshold fixo (emergente); variação 5 anos -18.5 p.p. |
| Reservas < 2 meses de importações | macro | — | — | Não aplicável |  | Não aplicável pelo perfil |
| Inflação > 25% ou deflação persistente com recessão | macro | 0,9 | 25,0 | Não |  |  |
| EMP > 2 dp | macro | — | — | Não aplicável |  | Não aplicável pelo perfil |
| Serviço da dívida/exportações > 40% | macro | 18,5 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | nenhum | guerra (≥1.000 mortes/ano) ou controlo territorial | Não |  |  |
| Default / debt distress | existencial | default | incumprimento, atrasados, reestruturação ou DSA «em distress» | **Sim** |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | -4,7 | 10,0 | Não |  |  |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | -12,7 | 20,0 | Não |  |  |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 4,50 | 2025 | Observado | 100,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 22 713,13 | 2025 | Observado | 72,3 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Produção industrial (var. anual %) | 3,04 | 2025 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | — | — | Excluído | — | 15% | Sem dados |
| VA da manufatura (% PIB) | 4,78 | 2025 | Observado | 0,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 0,90 | 2025 | Observado | 100,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Taxa de juros real ex-post (p.p.) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| NPLs (% crédito) | 8,92 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | — | — | Não aplicável | — | 20% | Não aplicável pelo perfil |
| Endividamento privado › Crédito ao setor privado (% PIB) | 38,09 | 2025 | Observado | 90,5 | 15% × 60% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| Endividamento privado › Dívida das famílias (% PIB) | — | — | Excluído | — | 15% × 40% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | 1,83 | 2025 | Observado | 100,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 57,32 | 2025 | Observado | 100,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 4,01 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 99,90 | 2025 | Observado | 0,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 53,20 | 2020 | Excluído | — | 10% | Fora da janela de idade (5 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | — | — | Excluído | — | 4% | Sem dados |
| Conta corrente (% PIB) | -38,70 | 2025 | Observado | 0,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | — | — | Não aplicável | — | 13% | Não aplicável pelo perfil |
| Dívida externa (% PIB; líquida em P1/P3) | 96,21 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 18,51 | 2025 | Observado | 0,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | -31,86 | 2025 | Derivado (método) | 0,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 5,48 | 2025 | Observado | 100,0 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 97,89 | 2024 | Derivado (método) | 0,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |
| Combustíveis (% das exportações de bens) | 0,01 | 2023 | Observado | 100,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |
| Dívida externa de curto prazo (% das reservas) | 111,35 | 2024 | Observado | 0,0 | 6% | Banco Mundial WDI (DT.DOD.DSTC.IR.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | 22,25 | 2025 | Triangulado | 18,3 | 20% × 20% | Imputação prudente: percentil 25 de 12 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 63,63 | 2025 | Triangulado | 0,0 | 20% × 40% | Imputação prudente: percentil 25 de 17 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,45 | 2025 | Triangulado | 0,0 | 15% × 40% | Imputação prudente: percentil 25 de 12 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 4,60 | 2025 | Triangulado | 67,5 | 15% × 40% | Imputação prudente: percentil 25 de 12 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 33,30 | 2024 | Observado | 26,8 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 29,33 | 2023 | Observado | 53,4 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 71,29 | 2024 | Projeção | 42,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 3,00 | 2024 | Observado | 94,4 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 80,00 | 2024 | Observado | 0,0 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 1,16 | 2018 | Excluído | — | 15% × 10% | Fora da janela de idade (7 anos > 6) |
| Educação › Matrícula no ensino superior (%) | — | — | Excluído | — | 10% × 30% | Sem dados |
| Educação › LAYS (anos; provisório) | 8,01 | 2020 | Observado | 50,2 | 10% × 20% | Banco Mundial WDI (HD.HCI.LAYS) |
| Educação › Anos esperados de escolaridade | 13,79 | 2025 | Observado | 75,8 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 91,05 | 2025 | Observado | 84,2 | 10% × 20% | UNESCO via Banco Mundial (SE.PRM.CMPT.ZS); Taxa bruta de conclusão do ensino primário (pode passar de 100%) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 69,31 | 2024 | Derivado (método) | 46,5 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | — | — | Excluído | — | 5% | Sem dados |
| Casamento infantil (%) | — | — | Excluído | — | 5% | Sem dados |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 0,17 | 2024 | Derivado (substituição) | 100,0 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 64,87 | 2025 | Triangulado | 49,6 | 5% × 35% | Imputação prudente: percentil 25 de 16 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 62,50 | 2025 | Observado | 8,3 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 40,71 | 2024 | Derivado (substituição) | 0,0 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 54,41 | 2025 | Derivado (método) | 55,5 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 97,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 80,37 | 2017 | Excluído | — | 20% × 25% | Fora da janela de idade (8 anos > 3) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 94,00 | 2024 | Observado | 97,8 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 85,19 | 2022 | Observado | 50,6 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 82,05 | 2024 | Observado | 100,0 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | — | — | Excluído | — | 15% | Sem dados |
| Homicídios (por 100 mil habitantes) | 27,06 | 2023 | Observado | 0,0 | 10% | Banco Mundial WDI (VC.IHR.PSRC.P5) |
| Refugiados que fugiram do país (% da população) | 0,15 | 2025 | Derivado (método) | 100,0 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 80,10 | 2025 | Derivado (método) | 87,6 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 57,84 | 2025 | Derivado (método) | 59,8 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 68,93 | 2025 | Derivado (método) | 73,7 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 60,00 | 2024 | Observado | 75,0 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 64,08 | 2025 | Derivado (método) | 67,6 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 1,48 | 2024 | Projeção | 20,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 13,20 | 2025 | Projeção | 11,5 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,37 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 37,60 | 2025 | Triangulado | 19,0 | 25% | Imputação prudente: percentil 25 de 13 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 92,00 | 2025 | Derivado (método) | 100,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 70,60 | 2025 | Triangulado | 58,9 | 15% | Imputação prudente: percentil 25 de 13 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| WGI Voice & Accountability (percentil) | 66,83 | 2025 | Derivado (método) | 71,0 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 38,45 | 2025 | Triangulado | 26,2 | 10% | Imputação prudente: percentil 25 de 14 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Empoderamento político das mulheres (V-Dem × 100) | 72,20 | 2025 | Triangulado | 63,4 | 10% | Imputação prudente: percentil 25 de 13 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
