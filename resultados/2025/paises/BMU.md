# Bermuda — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P4 · Grupo de dívida: emergente

## Saída obrigatória

**Método: v7.9 · Classificação: Indeterminada — dados insuficientes (sem dados económicos centrais) · Score: 62,3/100 · Fit share: 31% · Vetos: 0 macro + 0 existencial · Incerteza: ±20 · Confiança: —**

Classificação indeterminada (cobertura mínima falhada (blocos com dados: A, F2, G, H)). Cenário central: 62,3. Cenário pessimista: 27,6. Cenário optimista: 85,2.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 45,5 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 45,5 | 55% | `█████████░░░░░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | — | ×1,00 — série de 5 anos em 0/9 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| C Fiscal | 13,0% | — | ×1,00 — série de 5 anos em 0/6 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| D Setor Externo | 16,0% | 72,1 | ×1,00 — série de 5 anos em 3/11 indicadores — ×1,00 declarado | 58,1 | 18% ⚠ Parcial | `████████████░░░░░░░░` |
| E Trabalho e Social | 16,0% | 80,5 | ×1,00 — série de 5 anos em 2/26 indicadores — ×1,00 declarado | 70,8 | 34% ⚠ Parcial | `██████████████░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 90,9 | ×1,00 — série de 5 anos em 6/13 indicadores — ×1,00 declarado | 89,6 | 48% ⚠ Parcial | `██████████████████░░` |
| F2 Governação e Estado de direito | 7,0% | 87,1 | ×1,00 — estável (+2,3 pontos) | 87,1 | 90% | `█████████████████░░░` |
| G Demografia e Migração | 10,0% | 18,2 | ×1,00 — só 2 variação(ões) válida(s) (< 3) — ×1,00 declarado | 18,2 | 85% | `████░░░░░░░░░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 78,4 | ×1,00 — série de 5 anos em 0/7 indicadores — ×1,00 declarado | 78,4 | 90% | `████████████████░░░░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | — | — | Não verificável |  | Dívida pública sem dado válido |
| Reservas < 2 meses de importações | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Inflação > 25% ou deflação persistente com recessão | macro | — | 25,0 | Não verificável |  | Sem dado válido |
| EMP > 2 dp | macro | — | 2,0 | Não verificável |  | Sem dado válido |
| Serviço da dívida/exportações > 40% | macro | — | 40,0 | Não verificável |  | Sem dado válido |
| Conflito armado ativo | existencial | nenhum | guerra (≥1.000 mortes/ano) ou controlo territorial | Não |  |  |
| Default / debt distress | existencial | nenhum | incumprimento, atrasados, reestruturação ou DSA «em distress» | Não |  |  |
| Risco bancário: crédito > 10 p.p. do PIB acima da tendência | alerta | — | 10,0 | Não verificável |  | Sem dado válido |
| Crédito a subir depressa: > 20 p.p. do PIB em 5 anos | alerta | — | 20,0 | Não verificável |  | Sem dado válido |

## Folha de cálculo por bloco (Passo 3)

### A. Atividade e Transformação Produtiva

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Crescimento do PIB real (%) | — | — | Excluído | — | 25% | Sem dados |
| PIB per capita PPP (USD int.) | 118 727,97 | 2024 | Observado | 100,0 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 11,04 | 2024 | Observado | 0,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | 4,66 | 2024 | Derivado (substituição) | 100,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | — | — | Excluído | — | 15% | Sem dados |
| VA da manufatura (% PIB) | 0,31 | 2024 | Observado | 0,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | — | — | Excluído | — | 20% | Sem dados |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Excluído | — | 10% | Sem dados |
| Taxa de juros real ex-post (p.p.) | — | — | Excluído | — | 10% | Derivado sem entradas: taxa_politica, inflacao_ipc |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | — | — | Excluído | — | 20% | Sem dados |
| Endividamento privado › Crédito ao setor privado (% PIB) | — | — | Excluído | — | 15% × 60% | Sem dados |
| Endividamento privado › Dívida das famílias (% PIB) | — | — | Excluído | — | 15% × 40% | Sem dados |

### C. Fiscal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Saldo primário do governo geral (% PIB) | — | — | Excluído | — | 22% | Sem dados |
| Receita (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Juros (% receita) | — | — | Excluído | — | 13% | Sem dados |
| Dívida pública (% PIB) | — | — | Excluído | — | 20% | Sem dados |
| Risco de debt distress (DSA BM–FMI) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Regras fiscais e conselhos | — | — | Excluído | — | 5% | Sem dados |
| Proteção social — população coberta por pelo menos uma prestação (%) | 80,00 | 2021 | Excluído | — | 10% | Fora da janela de idade (4 anos > 3) |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | 30,09 | 2024 | Observado | 100,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | — | — | Excluído | — | 10% | Sem dados |
| Reservas brutas (meses de importações) | — | — | Excluído | — | 13% | Derivado sem entradas: reservas_brutas, importacoes_bs |
| Dívida externa (% PIB; líquida em P1/P3) | — | — | Excluído | — | 10% | Sem dados |
| Serviço da dívida externa (% exportações) | — | — | Excluído | — | 13% | Sem dados |
| Basic Balance (CC + IED líquido, % PIB) | — | — | Excluído | — | 8% | Derivado sem entradas: conta_corrente |
| Remessas (% PIB) | 24,23 | 2024 | Observado | 5,1 | 5% | Banco Mundial WDI (BX.TRF.PWKR.DT.GD.ZS) |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |
| Combustíveis (% das exportações de bens) | 0,02 | 2025 | Observado | 100,0 | 8% | Banco Mundial WDI (TX.VAL.FUEL.ZS.UN) |
| Dívida externa de curto prazo (% das reservas) | — | — | Excluído | — | 6% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | 15,09 | 2025 | Triangulado | 66,1 | 20% × 20% | Imputação prudente: percentil 25 de 56 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2010) |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 1,09 | 2025 | Triangulado | 100,0 | 20% × 40% | Imputação prudente: percentil 25 de 67 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,27 | 2025 | Triangulado | 100,0 | 15% × 40% | Imputação prudente: percentil 25 de 40 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 0,00 | 2025 | Triangulado | 100,0 | 15% × 40% | Imputação prudente: percentil 25 de 40 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | — | — | Excluído | — | 15% × 25% | Sem dados |
| Saúde e alimentação › OOP saúde (% despesa) | — | — | Excluído | — | 15% × 15% | Sem dados |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 82,49 | 2024 | Projeção | 100,0 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | — | — | Excluído | — | 15% × 15% | Sem dados |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Saúde e alimentação › Médicos por 1.000 habitantes | — | — | Excluído | — | 15% × 10% | Sem dados |
| Educação › Matrícula no ensino superior (%) | 17,34 | 2023 | Observado | 0,0 | 10% × 30% | Banco Mundial WDI (SE.TER.ENRR) |
| Educação › LAYS (anos; provisório) | — | — | Excluído | — | 10% × 20% | Sem dados |
| Educação › Anos esperados de escolaridade | — | — | Excluído | — | 10% × 30% | Sem dados |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | 102,19 | 2015 | Excluído | — | 10% × 20% | Fora da janela de idade (10 anos > 5) |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | — | — | Excluído | — | 5% | Sem dados |
| Casamento infantil (%) | — | — | Excluído | — | 5% | Sem dados |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 77,37 | 2025 | Triangulado | 91,2 | 5% × 35% | Imputação prudente: percentil 25 de 63 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | — | — | Excluído | — | 5% × 30% | Sem dados |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 89,71 | 2025 | Derivado (método) | 99,6 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 99,94 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | — | — | Excluído | — | 20% × 25% | Sem dados |
| Digitalização › Assinaturas móveis por 100 hab. | 96,68 | 2024 | Observado | 88,9 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 98,37 | 2017 | Excluído | — | 10% × 33% | Fora da janela de idade (8 anos > 3) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | — | — | Excluído | — | 15% | Sem dados |
| Homicídios (por 100 mil habitantes) | 6,18 | 2023 | Observado | 44,1 | 10% | Banco Mundial WDI (VC.IHR.PSRC.P5) |
| Refugiados que fugiram do país (% da população) | 0,01 | 2025 | Derivado (método) | 100,0 | 5% | ACNUR via Our World in Data (refugee-population-by-country-or-territory-of-origin); Banco Mundial WDI (SP.POP.TOTL); Refugiados com origem no país, em % da população que ficou |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 83,98 | 2025 | Derivado (método) | 92,5 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 75,49 | 2025 | Derivado (método) | 81,9 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 84,47 | 2025 | Derivado (método) | 93,1 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | — | — | Excluído | — | 60% × 16% | Sem dados |
| WGI Rule of Law (percentil) | 78,16 | 2025 | Derivado (método) | 85,2 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 1,41 | 2024 | Projeção | 1,3 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 22,61 | 2025 | Projeção | 0,0 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,00 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 57,10 | 2025 | Triangulado | 67,8 | 25% | Imputação prudente: percentil 25 de 55 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 83,00 | 2025 | Triangulado | 100,0 | 20% | Imputação prudente: percentil 25 de 65 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Liberdade de expressão (V-Dem × 100) | 75,60 | 2025 | Triangulado | 73,1 | 15% | Imputação prudente: percentil 25 de 55 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| WGI Voice & Accountability (percentil) | 65,84 | 2025 | Triangulado | 69,8 | 10% | Imputação prudente: percentil 25 de 74 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos (último dado próprio: 2017) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 29,94 | 2025 | Triangulado | 60,2 | 10% | Imputação prudente: percentil 25 de 57 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Empoderamento político das mulheres (V-Dem × 100) | 83,80 | 2025 | Triangulado | 96,6 | 10% | Imputação prudente: percentil 25 de 55 países (mesmo grupo de rendimento); Sem dado recente: valor estimado a partir de países parecidos |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
