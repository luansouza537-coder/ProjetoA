# Haiti — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: fronteira

## Saída obrigatória

**Método: v7.9 · Classificação: Crítico (2+ vetos) · Score: 42,0/100 · Fit share: 75% · Vetos: 1 macro + 1 existencial · Incerteza: ±10 · Confiança: Alta**

- Classe central: Crítico; faixa Crítico a Crítico — teto Moderado (governação: F2 < 35); teto Moderado (liberdades: H < 25)
- Limites extremos: mínimo 35,0 · máximo 51,8 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 14,7 | ×1,00 — estável (-2,8 pontos) | 14,7 | 95% | `███░░░░░░░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | 30,8 | ×1,00 — série de 5 anos em 4/9 indicadores — ×1,00 declarado | 30,8 | 59% | `██████░░░░░░░░░░░░░░` |
| C Fiscal | 13,0% | 64,7 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 64,7 | 85% | `█████████████░░░░░░░` |
| D Setor Externo | 16,0% | 81,4 | ×1,00 — estável (+3,1 pontos) | 81,4 | 83% | `████████████████░░░░` |
| E Trabalho e Social | 16,0% | 23,9 | ×1,00 — estável (-0,2 pontos) | 23,9 | 76% | `█████░░░░░░░░░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 11,4 | ×1,00 — estável (-0,6 pontos) | 11,4 | 87% | `██░░░░░░░░░░░░░░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 0,5 | ×1,00 — estável (-2,2 pontos) | 0,5 | 100% | `░░░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 94,9 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 94,9 | 85% | `███████████████████░` |
| H Liberdades e direitos | 12,0% | 21,7 | ×0,95 — deteriorando (-5,4 pontos) | 20,6 | 90% | `████░░░░░░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 12,3 | 55,0 | Não |  | Limiar: threshold fixo (fronteira) |
| Reservas < 2 meses de importações | macro | 6,8 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 28,3 | 25,0 | **Sim** |  |  |
| EMP > 2 dp | macro | -0,6 | 2,0 | Não |  |  |
| Serviço da dívida/exportações > 40% | macro | 5,9 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | guerra | guerra (≥1.000 mortes/ano) ou controlo territorial | **Sim** |  |  |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | -3,3 | 10,0 | Não |  |  |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | -5,4 | 20,0 | Não |  |  |

Teste de funcionalidade do Estado (5.2): **indeterminado**

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | -2,70 | 2025 | Observado | 0,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 3 133,72 | 2025 | Observado | 26,5 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 12,06 | 2025 | Observado | 0,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | -5,11 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 46,61 | 2025 | Observado | 0,0 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 20,20 | 2025 | Observado | 100,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 28,30 | 2025 | Observado | 0,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | -15,91 | 2025 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (FR.INR.RINR); Taxa de empréstimo real (deflator do PIB) em vez da taxa de política |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | -0,62 | 2025 | Derivado (método) | 100,0 | 20% | Banco Mundial WDI (PA.NUS.FCRF); Banco Mundial WDI (FI.RES.TOTL.CD); Pressão cambial: %Δ câmbio − w·%Δ reservas, em desvios-padrão face aos 10–20 anos anteriores |
| Endividamento privado › Crédito ao setor privado (% PIB) | 3,21 | 2025 | Observado | 0,0 | 15% × 60% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS); Aviso: queda brusca em 2025, em plena crise de segurança; causa por confirmar |
| Endividamento privado › Dívida das famílias (% PIB) | — | — | Excluído | — | 15% × 40% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | 0,00 | 2025 | Observado | 100,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 5,12 | 2025 | Observado | 0,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 5,61 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 12,30 | 2025 | Observado | 100,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Excluído | — | 10% | Sem dados |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 6,60 | 2022 | Derivado (substituição) | 0,0 | 10% | OIT (ODS 1.3.1) via Our World in Data (share-covered-by-one-social-protection-benefit); População coberta por pelo menos uma prestação social (%) em vez da despesa em % do PIB |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -12,77 | 2025 | Observado | 0,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | 1,40 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 6,77 | 2024 | Observado | 100,0 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 2,58 | 2025 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB; Aviso: queda brusca em 2025, em plena crise de segurança; causa por confirmar |
| Serviço da dívida externa (% exportações) | 5,95 | 2025 | Observado | 100,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | 1,48 | 2024 | Derivado (método) | 100,0 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 16,95 | 2024 | Observado | 53,7 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | 80,64 | 2024 | Derivado (método) | 0,0 | 8% | Our World in Data (cereals-imports-vs-exports); Our World in Data (cereals-imports-vs-exports); Our World in Data (cereal-production); FAO: importações / (produção + importações − exportações) de cereais, em % |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |
| Combustíveis (% das exportações de bens) | 2,17 | 2017 | Excluído | — | 8% | Fora da janela de idade (8 anos > 2) |
| Dívida externa de curto prazo (% das reservas) | 4,76 | 2024 | Observado | 100,0 | 6% | Banco Mundial WDI (DT.DOD.DSTC.IR.ZS) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 14,94 | 2025 | Observado | 0,0 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › NEET (%) | 29,02 | 2025 | Triangulado | 0,0 | 20% × 20% | Imputação prudente: percentil 25 de 3 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2012) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 76,04 | 2025 | Derivado (substituição) | 0,0 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada), por falta da taxa de informalidade |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,36 | 2025 | Triangulado | 86,0 | 15% × 40% | Imputação prudente: percentil 25 de 25 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2012) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 23,00 | 2025 | Triangulado | 0,0 | 15% × 40% | Imputação prudente: percentil 25 de 25 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2012) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | 41,27 | 2016 | Excluído | — | 15% × 10% | Fora da janela de idade (9 anos > 5) |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | 0,34 | 2025 | Observado | 0,0 | 15% × 10% | PNUD via Our World in Data (inequality-adjusted-human-development-index) |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | 39,00 | 2024 | Observado | 4,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Saúde e alimentação › OOP saúde (% despesa) | 52,40 | 2023 | Observado | 0,0 | 15% × 15% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 65,12 | 2024 | Projeção | 0,8 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | 51,40 | 2024 | Observado | 0,0 | 15% × 15% | FAO via Banco Mundial (SN.ITK.DEFC.ZS); A FAO publica «< 2,5%» como 2,5 |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | 77,00 | 2024 | Observado | 0,0 | 15% × 10% | OMS/UNICEF via Banco Mundial (SH.IMM.MEAS); Crianças de 12–23 meses vacinadas contra o sarampo (%) |
| Saúde e alimentação › Médicos por 1.000 habitantes | 0,29 | 2022 | Observado | 0,0 | 15% × 10% | OMS via Banco Mundial (SH.MED.PHYS.ZS) |
| Educação › Matrícula no ensino superior (%) | — | — | Excluído | — | 10% × 30% | Sem dados |
| Educação › LAYS (anos; provisório) | 6,15 | 2020 | Observado | 3,7 | 10% × 20% | Banco Mundial WDI (HD.HCI.LAYS) |
| Educação › Anos esperados de escolaridade | 10,90 | 2025 | Observado | 17,9 | 10% × 30% | PNUD via Our World in Data (expected-years-of-schooling) |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | — | — | Excluído | — | 10% × 20% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | 52,92 | 2024 | Derivado (método) | 0,0 | 5% | OMS (ODS 3.d.1) via Our World in Data (ihr-core-capacity-index-sdgs); Média das capacidades do Regulamento Sanitário Internacional avaliadas nesse ano (0–100) |
| Taxa de suicídio (por 100 mil) | 7,81 | 2021 | Observado | 100,0 | 5% | OMS via Banco Mundial (SH.STA.SUIC.P5); Antigo (4 anos) |
| Casamento infantil (%) | 14,90 | 2017 | Excluído | — | 5% | Fora da janela de idade (8 anos > 5) |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | 1,62 | 2024 | Derivado (substituição) | 84,5 | 5% | OIT (ODS 8.8.2) via Our World in Data (level-of-national-compliance-with-labor-rights); Cumprimento dos direitos laborais (OIT, 0 = melhor, 10 = pior) em vez do índice da ITUC |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 83,65 | 2025 | Observado | 100,0 | 5% × 35% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | 61,25 | 2025 | Observado | 4,2 | 5% × 30% | Banco Mundial (Women, Business and the Law) via Our World in Data (women-business-and-the-law-index-score); Igualdade de direitos de mulheres e homens na lei (0–100) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | 38,74 | 2024 | Derivado (substituição) | 0,0 | 30% × 50% | Banco Mundial (Statistical Performance Indicators) (IQ.SPI.OVRL); Qualidade do sistema estatístico (SPI, 0–100) em vez da avaliação PEFA das finanças públicas |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 0,49 | 2025 | Derivado (método) | 0,0 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 73,32 | 2024 | Observado | 66,6 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 29,11 | 2024 | Observado | 0,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 53,90 | 2024 | Observado | 0,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | 6,00 | 2024 | Observado | 0,0 | 20% × 25% | OMS via Banco Mundial (EG.CFT.ACCS.ZS); População que cozinha com gás, eletricidade ou outros combustíveis limpos (%) |
| Digitalização › Assinaturas móveis por 100 hab. | 65,19 | 2022 | Observado | 0,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 47,86 | 2024 | Observado | 44,7 | 10% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | -3,93 | 2025 | Derivado (método) | 0,0 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |
| Homicídios (por 100 mil habitantes) | 41,15 | 2023 | Observado | 0,0 | 10% | Banco Mundial WDI (VC.IHR.PSRC.P5) |
| Refugiados que fugiram do país (% da população) | 1,52 | 2025 | Derivado (método) | 94,2 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 11,16 | 2025 | Derivado (método) | 1,5 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 5,39 | 2025 | Derivado (método) | 0,0 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 3,88 | 2025 | Derivado (método) | 0,0 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | 16,00 | 2024 | Observado | 1,7 | 60% × 16% | Transparência Internacional via Our World in Data (corruption-perceptions-index) |
| WGI Rule of Law (percentil) | 5,83 | 2025 | Derivado (método) | 0,0 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 2,62 | 2024 | Projeção | 87,5 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 4,79 | 2025 | Projeção | 100,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,27 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 9,80 | 2025 | Observado | 0,0 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 22,00 | 2025 | Derivado (método) | 0,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 79,90 | 2025 | Observado | 85,4 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 19,31 | 2025 | Derivado (método) | 11,6 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 31,12 | 2021 | Derivado (substituição) | 55,5 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 40,30 | 2025 | Observado | 0,0 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
