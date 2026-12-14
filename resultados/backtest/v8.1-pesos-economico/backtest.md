# Backtest do método v8.1-pesos-economico — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 3205 observações país-ano · 193 países.

> **Limites.** As séries são as revisadas de hoje, não as que se conheciam na época, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2835 | 108 | 3,8% | **0,77** | 0,72–0,82 |
| Crise cambial | 2005–2021 | 3054 | 142 | 4,6% | **0,71** | 0,66–0,76 |
| Default ou cambial | 2005–2021 | 2736 | 184 | 6,7% | **0,72** | 0,68–0,76 |
| Crise bancária | 2005–2014 | 1794 | 85 | 4,7% | **0,25** | 0,21–0,29 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,79 (51 crises) | 0,75 (57 crises) |
| Crise cambial | 0,61 (81 crises) | 0,84 (61 crises) |
| Default ou cambial | 0,67 (100 crises) | 0,78 (84 crises) |

## 2. Taxa de crise por classe

Porcentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,0% (0/529) | 0,9% (5/530) | 0,9% (5/529) | 14,0% (40/285) |
| Moderado | 2,6% (32/1214) | 3,0% (38/1270) | 5,4% (64/1196) | 4,3% (34/792) |
| Intermediário | 3,7% (28/754) | 4,3% (36/834) | 6,7% (48/715) | 1,8% (9/510) |
| Frágil | 12,2% (32/262) | 12,0% (40/334) | 20,0% (48/240) | 1,2% (2/173) |
| Crítico | 21,1% (16/76) | 26,7% (23/86) | 33,9% (19/56) | 0,0% (0/34) |

- **Default soberano:** os países Frágeis/Críticos tiveram 7,7 vezes mais crises do que os Fortes/Moderados (14,2% contra 1,8%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 6,3 vezes mais crises do que os Fortes/Moderados (15,0% contra 2,4%).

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
| credito_rapido | 262 | 2,8% vs 3,9% | 2,3% vs 4,9% | 5,2% vs 6,9% | 18,0% vs 3,6% |
| divida | 511 | 8,8% vs 3,0% | 7,5% vs 4,2% | 11,0% vs 6,0% | 0,0% vs 5,2% |
| emp | 49 | 5,6% vs 3,8% | 10,0% vs 4,6% | 7,1% vs 6,7% | 0,0% vs 4,8% |
| inflacao | 87 | 12,5% vs 3,7% | 41,5% vs 4,1% | 43,5% vs 6,4% | 0,0% vs 4,8% |
| reservas | 207 | 9,2% vs 3,5% | 23,3% vs 3,5% | 23,0% vs 5,9% | 0,8% vs 5,0% |
| risco_bancario | 264 | 3,1% vs 3,9% | 3,8% vs 4,7% | 7,1% vs 6,7% | 18,8% vs 3,2% |
| servico_divida | 84 | 9,2% vs 3,7% | 7,2% vs 4,6% | 14,3% vs 6,6% | 11,5% vs 4,6% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,60 | 0,63 | 0,31 |
| B | 0,66 | 0,75 | 0,68 | 0,40 |
| C | 0,68 | 0,63 | 0,61 | 0,30 |
| D | 0,67 | 0,56 | 0,60 | 0,55 |
| E | 0,61 | 0,64 | 0,61 | 0,17 |
| F1 | 0,68 | 0,67 | 0,67 | 0,25 |
| F2 | 0,72 | 0,75 | 0,74 | 0,27 |
| G | 0,48 | 0,42 | 0,44 | 0,75 |
| H | 0,62 | 0,68 | 0,66 | 0,20 |
| Fit share | 0,47 | 0,43 | 0,45 | 0,48 |

## 4. Por grupo de renda (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 1033 | 23 | 0,81 |
| medio alto | 805 | 78 | 0,62 |
| medio baixo | 635 | 42 | 0,71 |
| baixo | 263 | 41 | 0,58 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Sweden | 2006 | 93,7 | Forte | Crise bancária |
| Denmark | 2006 | 89,9 | Forte | Crise bancária |
| Austria | 2007 | 89,0 | Forte | Crise bancária |
| Netherlands | 2007 | 87,7 | Forte | Crise bancária |
| Germany | 2007 | 87,5 | Forte | Crise bancária |
| Ireland | 2005 | 86,9 | Forte | Crise bancária |
| France | 2006 | 86,1 | Forte | Crise bancária |
| Switzerland | 2006 | 85,9 | Forte | Crise bancária |
| United Kingdom | 2005 | 85,7 | Forte | Crise bancária |
| Luxembourg | 2006 | 85,6 | Forte | Crise bancária |
| Belgium | 2007 | 85,1 | Forte | Crise bancária |
| Slovenia | 2005 | 82,7 | Forte | Crise bancária |
| United States | 2006 | 79,8 | Forte | Crise bancária |
| Brazil | 2012 | 79,1 | Forte | Crise cambial |
| Iceland | 2005 | 77,5 | Moderado | Crise bancária |
| Iceland | 2005 | 77,5 | Moderado | Crise cambial |
| Colombia | 2013 | 76,5 | Forte | Crise cambial |
| Cyprus | 2008 | 75,7 | Forte | Crise bancária |
| Mongolia | 2006 | 74,8 | Moderado | Crise bancária |
| Latvia | 2006 | 74,8 | Moderado | Crise bancária |
| Azerbaijan | 2013 | 74,5 | Moderado | Crise cambial |
| Russian Federation | 2021 | 74,5 | Moderado | Default soberano |
| Suriname | 2013 | 74,5 | Moderado | Crise cambial |
| Italy | 2006 | 74,3 | Moderado | Crise bancária |
| Russian Federation | 2012 | 74,0 | Moderado | Crise cambial |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2015, 2016, 2017, 2018, 2019, 2020, 2021 | 55,3 |
| Ethiopia | 2008, 2012, 2016, 2017 | 42,2 |
| Mongolia | 2008, 2017, 2018, 2019 | 63,9 |
| Lao PDR | 2015, 2016, 2017, 2018 | 46,1 |
| Burundi | 2005, 2019, 2020 | 36,5 |
| Eritrea | 2006, 2007, 2008 | 22,9 |
| Pakistan | 2013, 2018 | 39,5 |
| Lebanon | 2015, 2016 | 47,8 |
| Viet Nam | 2010 | 61,1 |
| Maldives | 2011 | 60,1 |
| Yemen, Rep. | 2015 | 23,4 |
| Liberia | 2019 | 35,3 |
| Armenia | 2020 | 54,1 |
| Colombia | 2020 | 52,6 |
| Dominican Republic | 2020 | 54,5 |
| Montenegro | 2020 | 51,7 |

