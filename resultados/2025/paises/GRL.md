# Greenland — Análise de país (método v7.9)
Ano de referência: 2025 · Perfis: P2 · Grupo de dívida: emergente

## Saída obrigatória

**Método: v7.9 · Classificação: Indeterminada — dados insuficientes (sem dados económicos centrais) · Score: 75,2/100 · Fit share: 30% · Vetos: 0 macro + 0 existencial · Incerteza: ±20 · Confiança: —**

Classificação indeterminada (cobertura mínima falhada (blocos com dados: A, F2, G, H)). Cenário central: 75,2. Cenário pessimista: 32,1. Cenário optimista: 91,9.

## Scores por bloco

| Bloco | Peso | Score bruto | Trajetória | Score ajustado | Cobertura | |
|---|---|---|---|---|---|---|
| A Atividade e Transformação Produtiva | 9,0% | 63,6 | ×1,00 — estável (+4,1 pontos) | 63,6 | 55% | `█████████████░░░░░░░` |
| B Preços, Moeda e Financeiro | 10,0% | — | ×1,00 — série de 5 anos em 0/6 indicadores — ×1,00 declarado | — | 0% ⚠ Parcial | `` |
| C Fiscal | 13,0% | 100,0 | ×1,00 — série de 5 anos em 0/6 indicadores — ×1,00 declarado | 61,1 | 11% ⚠ Parcial | `████████████░░░░░░░░` |
| D Setor Externo | 16,0% | 0,0 | ×1,00 — série de 5 anos em 1/10 indicadores — ×1,00 declarado | 0,0 | 5% ⚠ Parcial | `░░░░░░░░░░░░░░░░░░░░` |
| E Trabalho e Social | 16,0% | 82,2 | ×1,00 — série de 5 anos em 1/26 indicadores — ×1,00 declarado | 70,0 | 31% ⚠ Parcial | `██████████████░░░░░░` |
| F1 Capacidade Estatal | 7,0% | 95,2 | ×1,00 — série de 5 anos em 5/13 indicadores — ×1,00 declarado | 80,2 | 33% ⚠ Parcial | `████████████████░░░░` |
| F2 Governação e Estado de direito | 7,0% | 93,7 | ×0,95 — deteriorando (-5,3 pontos) | 89,0 | 90% | `██████████████████░░` |
| G Demografia e Migração | 10,0% | 63,7 | ×0,95 — deteriorando (-18,8 pontos) | 60,5 | 85% | `████████████░░░░░░░░` |
| H Liberdades e direitos | 12,0% | 92,6 | ×1,00 — série de 5 anos em 1/7 indicadores — ×1,00 declarado | 92,6 | 90% | `███████████████████░` |

Contágio regional: ICR — — ICR não calculado (0 parceiros utilizáveis < 3); sem penalização

## Tabela de vetos (Passo 5)

| Veto | Categoria | Valor | Limiar | Acionado? | Alerta? | Nota |
|---|---|---|---|---|---|---|
| Dívida pública/PIB acima do limiar e crescente | macro | — | — | Não verificável |  | Dívida pública sem dado válido |
| Reservas < 2 meses de importações | macro | — | — | Não aplicável |  | Não aplicável pelo perfil |
| Inflação > 25% ou deflação persistente com recessão | macro | — | 25,0 | Não verificável |  | Sem dado válido |
| EMP > 2 dp | macro | — | — | Não aplicável |  | Não aplicável pelo perfil |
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
| PIB per capita PPP (USD int.) | 78 905,58 | 2023 | Observado | 100,0 | 15% | Banco Mundial WDI (NY.GDP.PCAP.PP.CD) |
| FBKF (% PIB) | 34,69 | 2023 | Observado | 100,0 | 20% | Banco Mundial WDI (NE.GDI.FTOT.ZS) |
| Produção industrial (var. anual %) | -1,29 | 2023 | Derivado (substituição) | 0,0 | 10% | Banco Mundial WDI (NV.IND.TOTL.KD.ZG); Crescimento do VA da indústria (inclui construção) em vez da produção industrial |
| Emprego na agricultura (% emprego) | — | — | Excluído | — | 15% | Sem dados |
| VA da manufatura (% PIB) | 2,72 | 2023 | Observado | 0,0 | 10% | Banco Mundial WDI (NV.IND.MANF.ZS) |
| Vendas no varejo (var. anual real %) | — | — | Excluído | — | 5% | Sem dados |

### B. Preços, Moeda e Financeiro

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Inflação IPC (%) | — | — | Excluído | — | 20% | Sem dados |
| Inflação núcleo e expectativas › Inflação núcleo (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Inflação núcleo e expectativas › Expectativas de inflação a 12 meses (%) | — | — | Excluído | — | 10% × 50% | Sem dados |
| REER — desvio absoluto vs média de 10 anos (%) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| Taxa de juros real ex-post (p.p.) | — | — | Não aplicável | — | 10% | Não aplicável pelo perfil |
| NPLs (% crédito) | — | — | Excluído | — | 15% | Sem dados |
| EMP (dp) | — | — | Não aplicável | — | 20% | Não aplicável pelo perfil |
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
| Proteção social — população coberta por pelo menos uma prestação (%) | 100,00 | 2023 | Derivado (substituição) | 100,0 | 10% | OIT (ODS 1.3.1) via Our World in Data (share-covered-by-one-social-protection-benefit); População coberta por pelo menos uma prestação social (%) em vez da despesa em % do PIB |

### D. Setor Externo

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Balança comercial (% PIB) | -10,29 | 2023 | Observado | 0,0 | 4% | Banco Mundial WDI (NE.RSB.GNFS.ZS) |
| Conta corrente (% PIB) | — | — | Excluído | — | 10% | Sem dados |
| Reservas brutas (meses de importações) | — | — | Não aplicável | — | 13% | Não aplicável pelo perfil |
| Dívida externa (% PIB; líquida em P1/P3) | — | — | Excluído | — | 10% | Sem dados |
| Serviço da dívida externa (% exportações) | — | — | Excluído | — | 13% | Sem dados |
| Basic Balance (CC + IED líquido, % PIB) | — | — | Excluído | — | 8% | Derivado sem entradas: conta_corrente, ied_liquido |
| Remessas (% PIB) | — | — | Excluído | — | 5% | Sem dados |
| SSFSSR (definição pendente) | — | — | Não aplicável | — | 7% | Definição pendente (fora do denominador) |
| Dependência de importação de cereais (%) | — | — | Excluído | — | 8% | Sem dados |
| Dependência de importação de energia líquida (%; exportador ≤ 0) | — | — | Excluído | — | 8% | Sem dados |
| Combustíveis (% das exportações de bens) | 0,00 | 2018 | Excluído | — | 8% | Fora da janela de idade (7 anos > 2) |
| Dívida externa de curto prazo (% das reservas) | — | — | Excluído | — | 6% | Sem dados |

### E. Trabalho e Social

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Desemprego + Informalidade + NEET › Desemprego (%) | — | — | Excluído | — | 20% × 40% | Sem dados |
| Desemprego + Informalidade + NEET › NEET (%) | 10,09 | 2025 | Triangulado | 99,4 | 20% × 20% | Imputação prudente: percentil 25 de 31 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Desemprego + Informalidade + NEET › Emprego informal (% do emprego) | 2,22 | 2025 | Triangulado | 100,0 | 20% × 40% | Imputação prudente: percentil 25 de 32 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Gini (0–1) | 0,34 | 2025 | Triangulado | 100,0 | 15% × 40% | Imputação prudente: percentil 25 de 29 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Pobreza monetária (% na linha internacional; provisório) | 0,40 | 2025 | Triangulado | 100,0 | 15% × 40% | Imputação prudente: percentil 25 de 29 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Gini + Pobreza + IDH-D › Pobreza multidimensional (% MPI; provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Gini + Pobreza + IDH-D › IDH-D (provisório) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Saúde e alimentação › Mortalidade infantil (por 1.000) | — | — | Excluído | — | 15% × 25% | Sem dados |
| Saúde e alimentação › OOP saúde (% despesa) | — | — | Excluído | — | 15% × 15% | Sem dados |
| Saúde e alimentação › Esperança de vida à nascença (anos) | 70,27 | 2024 | Projeção | 35,2 | 15% × 25% | Banco Mundial WDI (SP.DYN.LE00.IN) |
| Saúde e alimentação › Subnutrição (% da população) | — | — | Excluído | — | 15% × 15% | Sem dados |
| Saúde e alimentação › Vacinação contra o sarampo (% das crianças de 12–23 meses) | — | — | Excluído | — | 15% × 10% | Sem dados |
| Saúde e alimentação › Médicos por 1.000 habitantes | — | — | Excluído | — | 15% × 10% | Sem dados |
| Educação › Matrícula no ensino superior (%) | — | — | Excluído | — | 10% × 30% | Sem dados |
| Educação › LAYS (anos; provisório) | — | — | Excluído | — | 10% × 20% | Sem dados |
| Educação › Anos esperados de escolaridade | — | — | Excluído | — | 10% × 30% | Sem dados |
| Educação › Conclusão do ensino primário (% da idade; taxa bruta) | — | — | Excluído | — | 10% × 20% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário médio PPP mensal (provisório) | — | — | Excluído | — | 10% × 50% | Sem dados |
| Salário Médio + Mínimo (PPP mensal) › Salário mínimo PPP mensal | — | — | Excluído | — | 10% × 50% | Sem dados |
| Preparação para emergências de saúde (OMS SPAR, 0–100) | — | — | Excluído | — | 5% | Sem dados |
| Taxa de suicídio (por 100 mil) | — | — | Excluído | — | 5% | Sem dados |
| Casamento infantil (%) | — | — | Excluído | — | 5% | Sem dados |
| Direitos laborais — cumprimento (OIT, 0 a 10; 0 = melhor) | — | — | Excluído | — | 5% | Sem dados |
| Cobertura de pensões (%) | — | — | Não aplicável | — | 5% | Opcional sem dados (fora do denominador) |
| Igualdade de género › SIGI (género) | — | — | Excluído | — | 5% × 35% | Sem dados |
| Igualdade de género › Participação feminina no trabalho (% da masculina) | 84,44 | 2025 | Triangulado | 100,0 | 5% × 35% | Imputação prudente: percentil 25 de 32 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Igualdade de género › Igualdade de mulheres e homens na lei (0–100) | — | — | Excluído | — | 5% × 30% | Sem dados |

### F1. Capacidade Estatal

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Capacidade de implementação (PEFA + WGI GE) › Qualidade das estatísticas (SPI do Banco Mundial, 0–100; substitui o PEFA) | — | — | Excluído | — | 30% × 50% | Sem dados |
| Capacidade de implementação (PEFA + WGI GE) › WGI Government Effectiveness (percentil) | 88,73 | 2025 | Derivado (método) | 98,4 | 30% × 50% | Banco Mundial WGI (GOV_WGI_GE.EST) |
| Execução do investimento de capital (%) | — | — | Excluído | — | 10% | Sem dados |
| Infraestrutura básica › Acesso a água potável (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (SH.H2O.BASW.ZS) |
| Infraestrutura básica › Acesso a saneamento (%) | 62,50 | 2022 | Observado | 64,3 | 20% × 25% | Banco Mundial WDI (SH.STA.BASS.ZS) |
| Infraestrutura básica › Acesso a eletricidade (%) | 100,00 | 2024 | Observado | 100,0 | 20% × 25% | Banco Mundial WDI (EG.ELC.ACCS.ZS) |
| Infraestrutura básica › Acesso a gás ou eletricidade para cozinhar (%) | — | — | Excluído | — | 20% × 25% | Sem dados |
| Digitalização › Assinaturas móveis por 100 hab. | 118,64 | 2022 | Observado | 100,0 | 10% × 34% | Banco Mundial WDI (IT.CEL.SETS.P2) |
| Digitalização › Utilizadores de internet (%) | 69,48 | 2017 | Excluído | — | 10% × 33% | Fora da janela de idade (8 anos > 3) |
| Digitalização › EGDI (0–1) | — | — | Excluído | — | 10% × 33% | Sem dados |
| Crescimento da produtividade por trabalhador (%) | — | — | Excluído | — | 15% | Sem dados |
| Homicídios (por 100 mil habitantes) | 5,35 | 2016 | Excluído | — | 10% | Fora da janela de idade (9 anos > 5) |
| Refugiados que fugiram do país (% da população) | — | — | Excluído | — | 5% | Sem dados |

### F2. Governação e Estado de direito

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Governação (3 dimensões WGI) › WGI Political Stability (percentil) | 71,84 | 2025 | Derivado (método) | 77,3 | 60% × 34% | Banco Mundial WGI (GOV_WGI_PV.EST) |
| Governação (3 dimensões WGI) › WGI Regulatory Quality (percentil) | 87,25 | 2025 | Derivado (método) | 96,6 | 60% × 33% | Banco Mundial WGI (GOV_WGI_RQ.EST) |
| Governação (3 dimensões WGI) › WGI Control of Corruption (percentil) | 90,78 | 2025 | Derivado (método) | 100,0 | 60% × 17% | Banco Mundial WGI (GOV_WGI_CC.EST) |
| Governação (3 dimensões WGI) › Índice de Perceção da Corrupção (TI, 0–100) | — | — | Excluído | — | 60% × 16% | Sem dados |
| WGI Rule of Law (percentil) | 93,69 | 2025 | Derivado (método) | 100,0 | 40% | Banco Mundial WGI (GOV_WGI_RL.EST) |

### G. Demografia e Migração

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| Taxa de fecundidade total | 1,71 | 2024 | Projeção | 76,5 | 35% | Banco Mundial WDI (SP.DYN.TFRT.IN) |
| População com 65+ anos (% do total) | 11,53 | 2025 | Projeção | 35,3 | 35% | Banco Mundial WDI (SP.POP.65UP.TO.ZS) |
| Saldo migratório (% pop./ano) | -0,47 | 2025 | Projeção | 100,0 | 15% | Banco Mundial WDI (SM.POP.NETM); Banco Mundial WDI (SP.POP.TOTL); Migração líquida / população; desde 2024 é projeção da ONU (WPP 2024) |
| Emigração de qualificados (%) | — | — | Excluído | — | 15% | Sem dados |

### H. Liberdades e direitos

| Indicador | Valor | Ano | Tipo | Score | Peso interno | Fonte / nota |
|---|---|---|---|---|---|---|
| GRI — Government Restrictions Index (0–10) | — | — | Excluído | — | 10% | Sem dados |
| Democracia liberal (V-Dem × 100) | 64,20 | 2025 | Triangulado | 85,5 | 25% | Imputação prudente: percentil 25 de 31 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Direitos políticos e liberdades civis (Freedom House, 0–100) | 95,00 | 2025 | Triangulado | 100,0 | 20% | Imputação prudente: percentil 25 de 35 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Liberdade de expressão (V-Dem × 100) | 81,00 | 2025 | Triangulado | 88,6 | 15% | Imputação prudente: percentil 25 de 31 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| WGI Voice & Accountability (percentil) | 94,06 | 2025 | Derivado (método) | 100,0 | 10% | Banco Mundial WGI (GOV_WGI_VA.EST) |
| Liberdade de imprensa (pontuação RSF; 0 = mais livre) | 23,38 | 2025 | Triangulado | 86,5 | 10% | Imputação prudente: percentil 25 de 33 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |
| Empoderamento político das mulheres (V-Dem × 100) | 85,60 | 2025 | Triangulado | 100,0 | 10% | Imputação prudente: percentil 25 de 31 países (mesma região e rendimento); Sem dado recente: valor estimado a partir de países parecidos |

## Parecer (Passo 7)

_A preencher pelo analista: diagnóstico numa frase; 3 riscos; 3 oportunidades; 5 incertezas críticas; fatores idiossincráticos (Tier 3). O parecer interpreta, não altera os números._
