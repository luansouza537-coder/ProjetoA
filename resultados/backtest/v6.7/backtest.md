# Backtest do método v6.7 — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 3042 observações país-ano · 184 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2699 | 102 | 3,8% | **0,75** | 0,70–0,81 |
| Crise cambial | 2005–2021 | 2897 | 136 | 4,7% | **0,69** | 0,64–0,74 |
| Default ou cambial | 2005–2021 | 2602 | 178 | 6,8% | **0,69** | 0,65–0,74 |
| Crise bancária | 2005–2014 | 1694 | 85 | 5,0% | **0,32** | 0,27–0,37 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,75 (45 crises) | 0,74 (57 crises) |
| Crise cambial | 0,59 (77 crises) | 0,81 (59 crises) |
| Default ou cambial | 0,63 (94 crises) | 0,76 (84 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,4% (3/691) | 2,6% (18/702) | 2,9% (20/691) | 9,8% (39/396) |
| Moderado | 3,0% (31/1021) | 2,9% (31/1069) | 5,2% (52/993) | 5,0% (34/674) |
| Intermédio | 4,3% (30/703) | 4,1% (32/773) | 7,7% (51/663) | 2,2% (10/463) |
| Frágil | 10,9% (25/230) | 13,4% (38/284) | 18,1% (39/215) | 1,4% (2/140) |
| Crítico | 24,1% (13/54) | 24,6% (17/69) | 40,0% (16/40) | 0,0% (0/21) |

- **Default soberano:** os países Frágeis/Críticos tiveram 6,7 vezes mais crises do que os Fortes/Moderados (13,4% contra 2,0%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 5,6 vezes mais crises do que os Fortes/Moderados (15,6% contra 2,8%).

### Vetos macro: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| divida | 456 | 9,0% vs 3,0% | 8,1% vs 4,1% | 11,5% vs 6,2% | 0,0% vs 5,4% |
| inflacao | 74 | 8,3% vs 3,7% | 47,1% vs 4,2% | 38,1% vs 6,6% | 0,0% vs 5,1% |
| reservas | 225 | 8,8% vs 3,5% | 18,3% vs 3,7% | 21,0% vs 6,0% | 0,7% vs 5,4% |
| servico_divida | 85 | 10,8% vs 3,6% | 7,1% vs 4,6% | 16,1% vs 6,6% | 11,5% vs 4,9% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,61 | 0,63 | 0,31 |
| B | 0,63 | 0,78 | 0,68 | 0,31 |
| C | 0,68 | 0,63 | 0,60 | 0,31 |
| D | 0,65 | 0,51 | 0,58 | 0,58 |
| E | 0,58 | 0,63 | 0,59 | 0,19 |
| F1 | 0,66 | 0,67 | 0,66 | 0,31 |
| F2 | 0,68 | 0,74 | 0,72 | 0,28 |
| G | 0,47 | 0,42 | 0,44 | 0,75 |
| H | — | — | — | — |
| Fit share | 0,49 | 0,45 | 0,48 | 0,44 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 963 | 22 | 0,79 |
| medio alto | 766 | 79 | 0,61 |
| medio baixo | 632 | 41 | 0,65 |
| baixo | 241 | 36 | 0,56 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Sweden | 2006 | 90,6 | Forte | Crise bancária |
| Netherlands | 2007 | 90,2 | Forte | Crise bancária |
| Denmark | 2006 | 89,4 | Forte | Crise bancária |
| Ireland | 2005 | 87,0 | Forte | Crise bancária |
| Switzerland | 2007 | 85,1 | Forte | Crise bancária |
| Austria | 2007 | 84,6 | Forte | Crise bancária |
| United Kingdom | 2005 | 84,5 | Forte | Crise bancária |
| Belgium | 2007 | 84,2 | Forte | Crise bancária |
| Colombia | 2013 | 82,7 | Forte | Crise cambial |
| Azerbaijan | 2013 | 82,7 | Forte | Crise cambial |
| France | 2006 | 81,4 | Forte | Crise bancária |
| Luxembourg | 2006 | 81,0 | Forte | Crise bancária |
| Germany | 2007 | 80,6 | Forte | Crise bancária |
| Slovenia | 2006 | 80,2 | Forte | Crise bancária |
| Mongolia | 2006 | 80,0 | Forte | Crise bancária |
| United States | 2006 | 79,5 | Forte | Crise bancária |
| Russian Federation | 2012 | 79,4 | Forte | Crise cambial |
| Suriname | 2013 | 78,4 | Forte | Crise cambial |
| Russian Federation | 2021 | 78,3 | Forte | Default soberano |
| Brazil | 2012 | 77,7 | Forte | Crise cambial |
| Argentina | 2011 | 77,7 | Forte | Crise cambial |
| Kazakhstan | 2014 | 76,1 | Forte | Crise cambial |
| Turkiye | 2015 | 76,1 | Forte | Crise cambial |
| Iceland | 2007 | 75,9 | Forte | Crise bancária |
| Iceland | 2007 | 75,9 | Forte | Crise cambial |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2016, 2017, 2018, 2019, 2020, 2021 | 65,5 |
| Burundi | 2005, 2019, 2020 | 38,3 |
| Ethiopia | 2008, 2012, 2017 | 43,6 |
| Mongolia | 2008, 2017, 2018 | 65,8 |
| Pakistan | 2013, 2018 | 39,6 |
| Lebanon | 2015, 2016 | 50,1 |
| Lao PDR | 2017, 2018 | 50,3 |
| Antigua and Barbuda | 2012 | 70,0 |
| Dominican Republic | 2020 | 53,0 |
| Montenegro | 2020 | 52,5 |

