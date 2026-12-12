# Backtest do método v7.0 — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 3318 observações país-ano · 197 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2921 | 111 | 3,8% | **0,74** | 0,69–0,79 |
| Crise cambial | 2005–2021 | 3159 | 143 | 4,5% | **0,71** | 0,66–0,76 |
| Default ou cambial | 2005–2021 | 2812 | 190 | 6,8% | **0,72** | 0,68–0,76 |
| Crise bancária | 2005–2014 | 1857 | 85 | 4,6% | **0,25** | 0,20–0,29 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,75 (54 crises) | 0,73 (57 crises) |
| Crise cambial | 0,61 (81 crises) | 0,83 (62 crises) |
| Default ou cambial | 0,67 (103 crises) | 0,79 (87 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,0% (0/538) | 0,9% (5/548) | 0,7% (4/538) | 14,7% (41/278) |
| Moderado | 2,6% (28/1093) | 2,7% (31/1129) | 5,2% (56/1080) | 4,9% (33/674) |
| Intermédio | 3,7% (32/867) | 3,9% (38/967) | 6,4% (53/828) | 1,3% (8/637) |
| Frágil | 9,8% (34/346) | 11,3% (47/417) | 17,7% (55/311) | 1,3% (3/225) |
| Crítico | 22,1% (17/77) | 22,4% (22/98) | 40,0% (22/55) | 0,0% (0/43) |

- **Default soberano:** os países Frágeis/Críticos tiveram 7,0 vezes mais crises do que os Fortes/Moderados (12,1% contra 1,7%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 6,2 vezes mais crises do que os Fortes/Moderados (13,4% contra 2,1%).

### Vetos macro: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| divida | 484 | 9,0% vs 3,0% | 7,6% vs 4,0% | 11,4% vs 6,1% | 0,0% vs 4,9% |
| emp | 56 | 7,5% vs 3,7% | 8,1% vs 4,5% | 9,4% vs 6,7% | 0,0% vs 4,6% |
| inflacao | 87 | 11,4% vs 3,7% | 41,5% vs 4,0% | 44,0% vs 6,4% | 0,0% vs 4,7% |
| reservas | 243 | 8,2% vs 3,5% | 19,3% vs 3,5% | 21,1% vs 5,9% | 0,7% vs 4,9% |
| servico_divida | 85 | 10,8% vs 3,6% | 7,1% vs 4,5% | 16,1% vs 6,6% | 11,5% vs 4,5% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,60 | 0,63 | 0,30 |
| B | 0,64 | 0,76 | 0,68 | 0,42 |
| C | 0,68 | 0,63 | 0,61 | 0,32 |
| D | 0,65 | 0,56 | 0,61 | 0,56 |
| E | 0,60 | 0,63 | 0,61 | 0,18 |
| F1 | 0,68 | 0,67 | 0,68 | 0,26 |
| F2 | 0,70 | 0,74 | 0,73 | 0,27 |
| G | 0,48 | 0,41 | 0,44 | 0,75 |
| H | 0,60 | 0,67 | 0,65 | 0,20 |
| Fit share | 0,49 | 0,40 | 0,46 | 0,45 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 1060 | 25 | 0,83 |
| medio alto | 831 | 79 | 0,63 |
| medio baixo | 652 | 42 | 0,66 |
| baixo | 269 | 44 | 0,61 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Sweden | 2007 | 92,1 | Forte | Crise bancária |
| Netherlands | 2007 | 90,2 | Forte | Crise bancária |
| Denmark | 2006 | 89,8 | Forte | Crise bancária |
| Ireland | 2005 | 88,2 | Forte | Crise bancária |
| Belgium | 2007 | 87,5 | Forte | Crise bancária |
| Austria | 2007 | 87,3 | Forte | Crise bancária |
| Switzerland | 2007 | 86,5 | Forte | Crise bancária |
| United Kingdom | 2005 | 85,5 | Forte | Crise bancária |
| Germany | 2007 | 85,5 | Forte | Crise bancária |
| France | 2006 | 85,3 | Forte | Crise bancária |
| Luxembourg | 2006 | 84,9 | Forte | Crise bancária |
| Slovenia | 2006 | 82,6 | Forte | Crise bancária |
| United States | 2006 | 80,0 | Forte | Crise bancária |
| Iceland | 2005 | 79,9 | Moderado | Crise bancária |
| Iceland | 2005 | 79,9 | Moderado | Crise cambial |
| Brazil | 2012 | 77,9 | Forte | Crise cambial |
| Cyprus | 2008 | 77,8 | Forte | Crise bancária |
| Argentina | 2011 | 76,3 | Forte | Crise cambial |
| Mongolia | 2006 | 75,5 | Forte | Crise bancária |
| Colombia | 2013 | 74,4 | Moderado | Crise cambial |
| Spain | 2005 | 74,0 | Moderado | Crise bancária |
| Italy | 2007 | 73,3 | Moderado | Crise bancária |
| Portugal | 2007 | 72,8 | Moderado | Crise bancária |
| Suriname | 2013 | 72,6 | Moderado | Crise cambial |
| Barbados | 2021 | 72,1 | Moderado | Default soberano |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2015, 2016, 2017, 2018, 2019, 2020, 2021 | 55,2 |
| Eritrea | 2006, 2007, 2008, 2015 | 24,7 |
| Burundi | 2005, 2019, 2020 | 34,4 |
| Ethiopia | 2008, 2012, 2017 | 37,9 |
| Mongolia | 2008, 2017, 2018 | 64,2 |
| Pakistan | 2013, 2018 | 35,2 |
| Lebanon | 2015, 2016 | 47,7 |
| Lao PDR | 2017, 2018 | 42,8 |
| Viet Nam | 2010 | 57,5 |
| Maldives | 2011 | 58,0 |
| Antigua and Barbuda | 2012 | 74,6 |
| Yemen, Rep. | 2015 | 24,6 |
| Liberia | 2019 | 36,2 |
| Dominican Republic | 2020 | 56,4 |
| Montenegro | 2020 | 53,6 |

