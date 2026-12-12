# Backtest do método v7.0-rascunho — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 2735 observações país-ano · 170 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2470 | 91 | 3,7% | **0,73** | 0,67–0,79 |
| Crise cambial | 2005–2021 | 2605 | 128 | 4,9% | **0,64** | 0,58–0,69 |
| Default ou cambial | 2005–2021 | 2379 | 165 | 6,9% | **0,65** | 0,60–0,69 |
| Crise bancária | 2005–2014 | 1508 | 85 | 5,6% | **0,34** | 0,29–0,40 |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,7% (4/601) | 3,1% (19/606) | 3,7% (22/597) | 10,8% (37/343) |
| Moderado | 2,8% (26/945) | 3,1% (30/972) | 5,1% (47/920) | 4,3% (25/588) |
| Intermédio | 3,9% (26/675) | 4,7% (34/717) | 8,0% (51/640) | 4,9% (22/449) |
| Frágil | 11,1% (22/199) | 12,0% (30/250) | 16,0% (30/187) | 0,9% (1/108) |
| Crítico | 26,0% (13/50) | 25,0% (15/60) | 42,9% (15/35) | 0,0% (0/20) |

- **Default soberano:** os países Frágeis/Críticos tiveram 7,2 vezes mais crises do que os Fortes/Moderados (14,1% contra 1,9%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 4,7 vezes mais crises do que os Fortes/Moderados (14,5% contra 3,1%).

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,66 | 0,60 | 0,61 | 0,32 |
| B | 0,61 | 0,77 | 0,68 | 0,31 |
| C | 0,68 | 0,62 | 0,59 | 0,31 |
| D | 0,67 | 0,51 | 0,58 | 0,58 |
| E | 0,57 | 0,60 | 0,57 | 0,17 |
| F1 | 0,65 | 0,65 | 0,65 | 0,30 |
| F2 | — | — | — | — |
| G | 0,48 | 0,41 | 0,43 | 0,74 |
| H | — | — | — | — |
| Fit share | 0,49 | 0,47 | 0,49 | 0,47 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 828 | 20 | 0,70 |
| medio alto | 711 | 71 | 0,55 |
| medio baixo | 610 | 41 | 0,64 |
| baixo | 230 | 33 | 0,52 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Sweden | 2006 | 89,9 | Forte | Crise bancária |
| Netherlands | 2007 | 88,6 | Forte | Crise bancária |
| Denmark | 2006 | 88,5 | Forte | Crise bancária |
| Azerbaijan | 2013 | 86,5 | Forte | Crise cambial |
| Ireland | 2005 | 85,1 | Forte | Crise bancária |
| Colombia | 2013 | 84,8 | Forte | Crise cambial |
| Russian Federation | 2012 | 84,4 | Forte | Crise cambial |
| Switzerland | 2007 | 84,0 | Forte | Crise bancária |
| Russian Federation | 2021 | 83,8 | Forte | Default soberano |
| Belgium | 2007 | 83,2 | Forte | Crise bancária |
| United Kingdom | 2005 | 83,0 | Forte | Crise bancária |
| Austria | 2007 | 82,8 | Forte | Crise bancária |
| Uzbekistan | 2015 | 81,4 | Forte | Crise cambial |
| Mongolia | 2006 | 81,0 | Forte | Crise bancária |
| Kazakhstan | 2014 | 80,7 | Forte | Crise cambial |
| Argentina | 2011 | 80,6 | Forte | Crise cambial |
| France | 2006 | 79,8 | Forte | Crise bancária |
| Suriname | 2013 | 79,0 | Forte | Crise cambial |
| Luxembourg | 2006 | 78,5 | Forte | Crise bancária |
| Slovenia | 2006 | 78,4 | Forte | Crise bancária |
| Ecuador | 2017 | 78,3 | Forte | Default soberano |
| Germany | 2007 | 78,0 | Forte | Crise bancária |
| Russian Federation | 2007 | 78,0 | Forte | Crise bancária |
| Turkiye | 2015 | 77,5 | Forte | Crise cambial |
| Kazakhstan | 2006 | 77,5 | Forte | Crise bancária |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Burundi | 2005, 2019, 2020 | 40,1 |
| Ethiopia | 2008, 2012, 2017 | 46,9 |
| Mongolia | 2008, 2017, 2018 | 65,8 |
| Pakistan | 2013, 2018 | 42,2 |
| Lebanon | 2015, 2016 | 51,0 |
| Lao PDR | 2017, 2018 | 52,9 |
| Greece | 2008 | 49,5 |
| Hungary | 2008 | 57,1 |
| Kazakhstan | 2008 | 72,7 |
| Dominican Republic | 2020 | 53,8 |
| Montenegro | 2020 | 48,7 |

