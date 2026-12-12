# Backtest do método v6.8 — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 3055 observações país-ano · 184 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2709 | 105 | 3,9% | **0,74** | 0,69–0,80 |
| Crise cambial | 2005–2021 | 2910 | 137 | 4,7% | **0,69** | 0,64–0,74 |
| Default ou cambial | 2005–2021 | 2612 | 181 | 6,9% | **0,69** | 0,65–0,73 |
| Crise bancária | 2005–2014 | 1707 | 85 | 5,0% | **0,33** | 0,27–0,38 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,75 (48 crises) | 0,73 (57 crises) |
| Crise cambial | 0,59 (78 crises) | 0,80 (59 crises) |
| Default ou cambial | 0,64 (97 crises) | 0,75 (84 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,0% (0/649) | 1,4% (9/658) | 1,2% (8/649) | 10,3% (37/360) |
| Moderado | 3,2% (33/1037) | 3,4% (37/1080) | 6,0% (61/1010) | 5,3% (36/674) |
| Intermédio | 4,4% (33/744) | 3,9% (32/818) | 7,8% (55/705) | 2,0% (10/505) |
| Frágil | 11,6% (26/225) | 14,7% (42/285) | 19,7% (41/208) | 1,4% (2/147) |
| Crítico | 24,1% (13/54) | 24,6% (17/69) | 40,0% (16/40) | 0,0% (0/21) |

- **Default soberano:** os países Frágeis/Críticos tiveram 7,1 vezes mais crises do que os Fortes/Moderados (14,0% contra 2,0%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 6,3 vezes mais crises do que os Fortes/Moderados (16,7% contra 2,6%).

### Vetos macro: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| divida | 456 | 9,0% vs 3,1% | 8,1% vs 4,2% | 11,5% vs 6,3% | 0,0% vs 5,4% |
| inflacao | 75 | 10,8% vs 3,8% | 45,7% vs 4,2% | 40,9% vs 6,6% | 0,0% vs 5,1% |
| reservas | 225 | 8,8% vs 3,6% | 18,3% vs 3,7% | 21,0% vs 6,1% | 0,7% vs 5,3% |
| servico_divida | 85 | 10,8% vs 3,7% | 7,1% vs 4,6% | 16,1% vs 6,7% | 11,5% vs 4,9% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,61 | 0,63 | 0,31 |
| B | 0,64 | 0,77 | 0,68 | 0,39 |
| C | 0,67 | 0,63 | 0,60 | 0,31 |
| D | 0,64 | 0,51 | 0,58 | 0,58 |
| E | 0,57 | 0,64 | 0,59 | 0,20 |
| F1 | 0,67 | 0,67 | 0,67 | 0,31 |
| F2 | 0,69 | 0,74 | 0,72 | 0,28 |
| G | 0,48 | 0,42 | 0,44 | 0,75 |
| H | — | — | — | — |
| Fit share | 0,50 | 0,45 | 0,48 | 0,43 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 963 | 22 | 0,80 |
| medio alto | 767 | 79 | 0,60 |
| medio baixo | 633 | 42 | 0,64 |
| baixo | 249 | 38 | 0,59 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Sweden | 2007 | 90,5 | Forte | Crise bancária |
| Netherlands | 2007 | 89,8 | Forte | Crise bancária |
| Denmark | 2006 | 87,6 | Forte | Crise bancária |
| Ireland | 2005 | 86,2 | Forte | Crise bancária |
| Belgium | 2007 | 84,9 | Forte | Crise bancária |
| Austria | 2007 | 84,8 | Forte | Crise bancária |
| Switzerland | 2007 | 84,1 | Forte | Crise bancária |
| United Kingdom | 2005 | 83,9 | Forte | Crise bancária |
| Colombia | 2013 | 82,8 | Forte | Crise cambial |
| France | 2006 | 82,4 | Forte | Crise bancária |
| Germany | 2007 | 81,7 | Forte | Crise bancária |
| Luxembourg | 2006 | 81,0 | Forte | Crise bancária |
| Slovenia | 2006 | 80,6 | Forte | Crise bancária |
| Azerbaijan | 2013 | 80,2 | Moderado | Crise cambial |
| Russian Federation | 2012 | 79,5 | Moderado | Crise cambial |
| Russian Federation | 2021 | 79,4 | Moderado | Default soberano |
| Argentina | 2011 | 79,1 | Forte | Crise cambial |
| Suriname | 2013 | 78,9 | Forte | Crise cambial |
| Mongolia | 2006 | 78,6 | Forte | Crise bancária |
| Brazil | 2012 | 78,3 | Forte | Crise cambial |
| Turkiye | 2015 | 78,2 | Forte | Crise cambial |
| United States | 2006 | 77,0 | Forte | Crise bancária |
| Kazakhstan | 2014 | 76,4 | Moderado | Crise cambial |
| Uzbekistan | 2015 | 75,0 | Moderado | Crise cambial |
| Ecuador | 2017 | 74,1 | Moderado | Default soberano |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2016, 2017, 2018, 2019, 2020, 2021 | 66,2 |
| Burundi | 2005, 2019, 2020 | 36,3 |
| Ethiopia | 2008, 2012, 2017 | 41,3 |
| Mongolia | 2008, 2017, 2018 | 65,6 |
| Pakistan | 2013, 2018 | 38,5 |
| Lebanon | 2015, 2016 | 52,1 |
| Lao PDR | 2017, 2018 | 48,6 |
| Antigua and Barbuda | 2012 | 70,0 |
| Dominican Republic | 2020 | 53,9 |
| Montenegro | 2020 | 54,4 |

