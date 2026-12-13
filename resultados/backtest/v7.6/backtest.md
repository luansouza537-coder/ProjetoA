# Backtest do método v7.6 — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 3205 observações país-ano · 193 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2832 | 109 | 3,8% | **0,75** | 0,69–0,80 |
| Crise cambial | 2005–2021 | 3054 | 142 | 4,6% | **0,72** | 0,67–0,76 |
| Default ou cambial | 2005–2021 | 2733 | 185 | 6,8% | **0,72** | 0,67–0,76 |
| Crise bancária | 2005–2014 | 1794 | 85 | 4,7% | **0,24** | 0,20–0,28 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,77 (52 crises) | 0,73 (57 crises) |
| Crise cambial | 0,62 (81 crises) | 0,83 (61 crises) |
| Default ou cambial | 0,67 (101 crises) | 0,77 (84 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,0% (0/490) | 0,8% (4/492) | 0,8% (4/490) | 15,9% (40/251) |
| Moderado | 2,3% (25/1068) | 3,0% (33/1117) | 5,2% (55/1054) | 5,0% (34/674) |
| Intermédio | 4,0% (35/874) | 3,7% (35/949) | 6,5% (54/837) | 1,3% (8/612) |
| Frágil | 10,2% (33/323) | 11,2% (46/409) | 17,6% (52/295) | 1,3% (3/223) |
| Crítico | 20,8% (16/77) | 27,6% (24/87) | 35,1% (20/57) | 0,0% (0/34) |

- **Default soberano:** os países Frágeis/Críticos tiveram 7,6 vezes mais crises do que os Fortes/Moderados (12,2% contra 1,6%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 6,1 vezes mais crises do que os Fortes/Moderados (14,1% contra 2,3%).

### Risco de crise bancária (indicador à parte, fora da nota)

A nota não antecipa as crises bancárias. O índice de risco bancário (`pipeline/risco_bancario.py`: crédito acima da tendência, subida do crédito, nível do crédito, dívida das famílias e capital dos bancos) tem AUC de **0,78** (85 crises em 1657 país-anos; valor alto = risco).

| Risco bancário | País-anos | Com crise bancária nos 3 anos seguintes |
|---|---|---|
| Baixo (< 25) | 984 | 1,8% (18) |
| Médio (25–50) | 386 | 5,7% (22) |
| Alto (≥ 50) | 287 | 15,7% (45) |

### Vetos macro e alertas: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| credito_rapido | 262 | 2,8% vs 4,0% | 2,3% vs 4,9% | 5,2% vs 6,9% | 18,0% vs 3,6% |
| divida | 511 | 8,8% vs 3,0% | 7,5% vs 4,2% | 11,0% vs 6,1% | 0,0% vs 5,2% |
| emp | 49 | 5,6% vs 3,8% | 10,0% vs 4,6% | 7,1% vs 6,8% | 0,0% vs 4,8% |
| inflacao | 87 | 12,5% vs 3,7% | 41,5% vs 4,1% | 43,5% vs 6,5% | 0,0% vs 4,8% |
| reservas | 207 | 9,2% vs 3,6% | 23,3% vs 3,5% | 23,0% vs 6,0% | 0,8% vs 5,0% |
| risco_bancario | 264 | 3,2% vs 3,9% | 3,8% vs 4,7% | 7,2% vs 6,7% | 18,8% vs 3,2% |
| servico_divida | 84 | 10,8% vs 3,7% | 7,2% vs 4,6% | 16,1% vs 6,6% | 11,5% vs 4,6% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,60 | 0,63 | 0,31 |
| B | 0,66 | 0,75 | 0,68 | 0,40 |
| C | 0,68 | 0,63 | 0,61 | 0,30 |
| D | 0,67 | 0,56 | 0,59 | 0,55 |
| E | 0,61 | 0,64 | 0,61 | 0,18 |
| F1 | 0,67 | 0,66 | 0,66 | 0,26 |
| F2 | 0,71 | 0,74 | 0,74 | 0,27 |
| G | 0,47 | 0,42 | 0,44 | 0,75 |
| H | 0,61 | 0,67 | 0,65 | 0,20 |
| Fit share | 0,47 | 0,42 | 0,45 | 0,48 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 1033 | 23 | 0,81 |
| medio alto | 802 | 79 | 0,63 |
| medio baixo | 635 | 42 | 0,68 |
| baixo | 263 | 41 | 0,58 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Sweden | 2007 | 92,1 | Forte | Crise bancária |
| Denmark | 2006 | 89,8 | Forte | Crise bancária |
| Netherlands | 2007 | 87,7 | Forte | Crise bancária |
| Austria | 2007 | 87,3 | Forte | Crise bancária |
| Ireland | 2005 | 87,1 | Forte | Crise bancária |
| United Kingdom | 2005 | 85,8 | Forte | Crise bancária |
| Germany | 2007 | 85,8 | Forte | Crise bancária |
| France | 2006 | 85,2 | Forte | Crise bancária |
| Luxembourg | 2006 | 85,1 | Forte | Crise bancária |
| Belgium | 2007 | 85,0 | Forte | Crise bancária |
| Switzerland | 2006 | 84,9 | Forte | Crise bancária |
| United States | 2006 | 80,9 | Forte | Crise bancária |
| Slovenia | 2005 | 80,8 | Forte | Crise bancária |
| Iceland | 2005 | 80,2 | Moderado | Crise bancária |
| Iceland | 2005 | 80,2 | Moderado | Crise cambial |
| Brazil | 2012 | 78,5 | Forte | Crise cambial |
| Cyprus | 2008 | 77,1 | Forte | Crise bancária |
| Spain | 2006 | 73,7 | Moderado | Crise bancária |
| Italy | 2006 | 73,4 | Moderado | Crise bancária |
| Colombia | 2013 | 73,0 | Moderado | Crise cambial |
| Latvia | 2006 | 73,0 | Moderado | Crise bancária |
| Argentina | 2011 | 72,6 | Moderado | Crise cambial |
| Hungary | 2005 | 72,3 | Moderado | Crise bancária |
| Suriname | 2013 | 71,9 | Moderado | Crise cambial |
| Portugal | 2007 | 71,8 | Moderado | Crise bancária |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2015, 2016, 2017, 2018, 2019, 2020, 2021 | 54,6 |
| Ethiopia | 2008, 2012, 2016, 2017 | 38,3 |
| Mongolia | 2008, 2017, 2018, 2019 | 64,3 |
| Lao PDR | 2015, 2016, 2017, 2018 | 42,6 |
| Burundi | 2005, 2019, 2020 | 34,4 |
| Eritrea | 2006, 2007, 2008 | 22,4 |
| Pakistan | 2013, 2018 | 36,2 |
| Lebanon | 2015, 2016 | 46,6 |
| Viet Nam | 2010 | 58,6 |
| Maldives | 2011 | 57,5 |
| Yemen, Rep. | 2015 | 23,2 |
| Liberia | 2019 | 34,5 |
| Armenia | 2020 | 55,6 |
| Colombia | 2020 | 51,8 |
| Dominican Republic | 2020 | 55,6 |
| Montenegro | 2020 | 52,9 |

