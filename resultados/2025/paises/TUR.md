# Turkiye — Análise de país (método v6.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: emergente

## Saída obrigatória

**Método: v6.9 · Classificação: Intermédio (1 veto macro) · Score: 57,4/100 · Fit share: 78% · Vetos: 1 macro + 0 existencial · Incerteza: ±10 · Confiança: Média**

- Classe central: Intermédio; faixa Frágil a Intermédio — teto Moderado (governação: F2 < 15); teto Moderado (liberdades: H < 25)
- Limites extremos: mínimo 46,3 · máximo 66,8 (informativos)

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 92,6 | ×1,05 — melhorando (+37,6 pontos) | 97,2 | 95% | `███████████████████░` |
| B Preços, Moeda e Financeiro | 10,0% | 60,0 | ×1,00 — série de 5 anos em 3/8 indicadores — ×1,00 declarado | 60,0 | 50% | `████████████░░░░░░░░` |
| C Fiscal | 13,0% | 99,1 | ×1,00 — só 1 variação(ões) válida(s) (< 3) — ×1,00 declarado | 99,1 | 83% | `████████████████████` |
| D Setor Externo | 16,0% | 58,7 | ×1,05 — melhorando (+32,4 pontos) | 61,6 | 91% | `████████████░░░░░░░░` |
| E Trabalho e Social | 16,0% | 67,4 | ×1,00 — série de 5 anos em 9/19 indicadores — ×1,00 declarado | 67,4 | 63% | `█████████████░░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 74,8 | ×1,00 — estável (-1,5 pontos) | 74,8 | 60% | `███████████████░░░░░` |
| F2 Governação e Estado de direito | 7,0% | 7,7 | ×1,00 — estável (-4,2 pontos) | 7,7 | 100% | `██░░░░░░░░░░░░░░░░░░` |
| G Demografia e Migração | 10,0% | 46,1 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 46,1 | 85% | `█████████░░░░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 1,8 | ×1,00 — estável (-0,9 pontos) | 1,8 | 90% | `░░░░░░░░░░░░░░░░░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | 23,7 | 70,0 | Não |  | Limiar: threshold fixo (emergente) |
| Reservas < 2 meses de importações | macro | 5,1 | 2,0 | Não |  |  |
| Inflação > 25% ou deflação persistente com recessão | macro | 34,9 | 25,0 | **Sim** |  |  |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | 25,0 | 40,0 | Não |  |  |
| Conflito armado ativo | existencial | baixa_intensidade | guerra (≥1.000 mortes/ano) ou controlo territorial | Não | ⚠ | Conflito de baixa intensidade (UCDP 25–999): alerta qualitativo |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | 3,70 | 2025 | Observado | 100,0 | 25% | FMI WEO (NGDP_RPCH) |
| PIB per capita PPP (USD int.) | 45 288,47 | 2025 | Observado | 88,3 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 30,59 | 2025 | Observado | 100,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 2,05 | 2024 | Derivado (substituição) | 68,4 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | 14,22 | 2025 | Observado | 85,9 | 15% | Banco Mundial WDI (SL.AGR.EMPL.ZS) |
| VA da manufatura (% PIB) | 16,84 | 2024 | Observado | 100,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | 34,90 | 2025 | Observado | 0,0 | 20% | FMI WEO (PCPIPCH) |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | — | — | Excluído | — | 10% | Derivado sem entradas: taxa_politica |
| Crédito ao setor privado (% PIB) | 45,78 | 2025 | Observado | 100,0 | 15% | Banco Mundial WDI (FS.AST.PRVT.GD.ZS) |
| NPLs (% crédito) | 1,65 | 2024 | Observado | 100,0 | 15% | Banco Mundial WDI (FB.AST.NPER.ZS) |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | -0,15 | 2025 | Observado | 97,0 | 22% | FMI Fiscal Monitor (GGXONLB_G01_GDP_PT) |
| Receita (% PIB) | 29,52 | 2025 | Observado | 100,0 | 20% | FMI Fiscal Monitor (GGR_G01_GDP_PT) |
| Juros (% receita) | 8,84 | 2025 | Derivado (método) | 100,0 | 13% | FMI (GGXONLB_G01_GDP_PT); FMI (GGXCNL_G01_GDP_PT); FMI (GGR_G01_GDP_PT); (saldo primário − saldo global) / receita |
| Dívida pública (% PIB) | 23,70 | 2025 | Observado | 100,0 | 20% | FMI WEO (GGXWDG_NGDP) |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social (% PIB) | — | — | Excluído | — | 10% | Sem dados |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -0,24 | 2025 | Observado | 95,3 | 7% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | -1,90 | 2025 | Observado | 100,0 | 10% | FMI WEO (BCA_NGDPD) |
| Reservas brutas (meses de importações) | 5,13 | 2025 | Observado | 70,9 | 13% | Banco Mundial WDI (FI.RES.TOTL.MO) |
| Dívida externa (% PIB; líquida em P1/P3) | 36,39 | 2025 | Derivado (substituição) | 68,0 | 10% | Banco Mundial WDI (DT.DOD.DECT.GN.ZS); Em % do RNB, não do PIB |
| Serviço da dívida externa (% exportações) | 25,03 | 2025 | Observado | 0,0 | 13% | Banco Mundial WDI (DT.TDS.DECT.EX.ZS) |
| Basic Balance (CC + IED líquido, % PIB) | -1,70 | 2025 | Derivado (método) | 14,8 | 8% | conta_corrente: FMI WEO (BCA_NGDPD); ied_liquido: Banco Mundial WDI (BN.KLT.DINV.CD); Banco Mundial WDI (NY.GDP.MKTP.CD) |
| Remessas (% PIB) | 0,05 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | 70,09 | 2024 | Observado | 0,0 | 8% | Banco Mundial WDI (EG.IMP.CONS.ZS) |
| Combustíveis (% das exportações de bens) | 5,44 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | 8,52 | 2025 | Observado | 29,6 | 20% × 40% | Banco Mundial WDI (SL.UEM.TOTL.ZS) |
| Desemprego + Informalidade + NEET › Informalidade (%) | 23,91 | 2025 | Derivado (substituição) | 100,0 | 20% × 40% | Banco Mundial WDI (SL.EMP.VULN.ZS); Emprego vulnerável (OIT, estimativa modelada) em vez da informalidade |
| Desemprego + Informalidade + NEET › NEET (%) | 23,33 | 2025 | Observado | 11,1 | 20% × 20% | Banco Mundial WDI (SL.UEM.NEET.ZS) |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,44 | 2023 | Observado | 13,0 | 15% × 40% | Banco Mundial WDI (SI.POV.GINI) |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 0,20 | 2023 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SI.POV.DDAY) |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Mortalidade infantil + OOP › Mortalidade infantil (por 1.000) | 8,00 | 2024 | Observado | 100,0 | 15% × 60% | Banco Mundial WDI (SP.DYN.IMRT.IN) |
| Mortalidade infantil + OOP › OOP saúde (% despesa) | 19,05 | 2023 | Observado | 100,0 | 15% × 40% | Banco Mundial WDI (SH.XPD.OOPC.CH.ZS) |
| Educação (Matrícula + LAYS) › Matrícula no ensino superior (%) | 105,89 | 2023 | Observado | 100,0 | 10% × 60% | Banco Mundial WDI (SE.TER.ENRR) |
| Educação (Matrícula + LAYS) › LAYS (anos; provisório) | 9,23 | 2020 | Observado | 80,7 | 10% × 40% | Banco Mundial WDI (HD.HCI.LAYS) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| IHR SPAR da OMS (substitui o GHS Index) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | 2,69 | 2021 | Excluído | — | 5% | Fora da janela de idade (4 anos > 3) |
| Casamento infantil (%) | 14,70 | 2018 | Excluído | — | 5% | Fora da janela de idade (7 anos > 5) |
| ITUC Global Rights Index (1–5+; 5+ = 5) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 50% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 51,67 | 2025 | Observado | 5,6 | 5% × 50% | Banco Mundial WDI (SL.TLF.CACT.FM.ZS) |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › PEFA (nota global) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 48,53 | 2025 | Derivado (método) | 33,7 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 20% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 95,99 | 2024 | Observado | 100,0 | 20% × 34% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 99,28 | 2024 | Observado | 100,0 | 20% × 33% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 33% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Digitalização › Assinaturas móveis por 100 hab. | 107,83 | 2024 | Observado | 100,0 | 15% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 89,77 | 2025 | Observado | 100,0 | 15% × 33% | Banco Mundial WDI (IT.NET.USER.ZS) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 15% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | 1,96 | 2025 | Derivado (método) | 98,1 | 15% | Banco Mundial WDI (SL.GDP.PCAP.EM.KD); Variação anual do PIB por trabalhador (PPP constante) |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 15,53 | 2025 | Derivado (método) | 0,0 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 46,57 | 2025 | Derivado (método) | 30,1 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 34,95 | 2025 | Derivado (método) | 9,0 | 60% × 33% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| WGI Rule of Law (percentil) | 26,21 | 2025 | Derivado (método) | 0,0 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 1,48 | 2024 | Observado | 20,0 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 10,57 | 2025 | Observado | 49,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,30 | 2025 | Derivado (método) | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 11,00 | 2025 | Observado | 0,0 | 25% | V-Dem via Our World in Data (liberal-democracy-index); Índice de democracia liberal do V-Dem (0–1) × 100 |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 32,00 | 2025 | Derivado (método) | 0,0 | 20% | Our World in Data (civil-liberties-score-fh); Our World in Data (political-rights-score-fh); Freedom House: liberdades civis (0–60) + direitos políticos (0–40) |
| Liberdade de expressão (V-Dem × 100) | 17,90 | 2025 | Observado | 0,0 | 15% | V-Dem via Our World in Data (freedom-of-expression-index); Liberdade de expressão e fontes alternativas de informação (V-Dem, 0–1) × 100 |
| WGI Voice & Accountability (percentil) | 22,77 | 2025 | Derivado (método) | 0,0 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 49,79 | 2021 | Derivado (substituição) | 0,0 | 10% | RSF via Our World in Data (press-freedom-index-rsf); Pontuação RSF (0 = mais livre) em vez da posição; a série do OWID para em 2021; Antigo (4 anos) |
| Empoderamento político das mulheres (V-Dem × 100) | 55,80 | 2025 | Observado | 16,6 | 10% | V-Dem via Our World in Data (women-political-empowerment-index); Empoderamento político das mulheres (V-Dem, 0–1) × 100 |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
