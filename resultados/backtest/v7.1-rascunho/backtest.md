# Backtest do método v7.1-rascunho — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 2852 observações país-ano · 176 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2562 | 97 | 3,8% | **0,75** | 0,70–0,81 |
| Crise cambial | 2005–2021 | 2718 | 128 | 4,7% | **0,68** | 0,63–0,73 |
| Default ou cambial | 2005–2021 | 2467 | 168 | 6,8% | **0,69** | 0,64–0,74 |
| Crise bancária | 2005–2014 | 1572 | 85 | 5,4% | **0,27** | 0,23–0,32 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,78 (42 crises) | 0,73 (55 crises) |
| Crise cambial | 0,57 (76 crises) | 0,83 (52 crises) |
| Default ou cambial | 0,63 (91 crises) | 0,75 (77 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,5% (3/600) | 1,3% (8/602) | 1,7% (10/598) | 9,9% (31/313) |
| Moderado | 3,0% (25/822) | 3,6% (31/850) | 5,9% (47/798) | 3,9% (20/517) |
| Intermédio | 3,5% (26/752) | 4,3% (35/808) | 7,3% (52/716) | 3,7% (19/515) |
| Frágil | 8,7% (26/298) | 10,4% (37/356) | 13,8% (39/282) | 6,3% (12/189) |
| Crítico | 18,9% (17/90) | 16,7% (17/102) | 27,4% (20/73) | 7,9% (3/38) |

- **Default soberano:** os países Frágeis/Críticos tiveram 5,6 vezes mais crises do que os Fortes/Moderados (11,1% contra 2,0%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 4,4 vezes mais crises do que os Fortes/Moderados (11,8% contra 2,7%).

### Vetos macro: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| boom_credito | 246 | 2,5% vs 3,9% | 4,1% vs 4,8% | 6,8% vs 6,8% | 20,2% vs 3,7% |
| crise_bancaria | 29 | 6,9% vs 3,8% | 7,4% vs 4,7% | 11,1% vs 6,8% | — |
| divida | 411 | 9,6% vs 2,9% | 8,2% vs 4,2% | 11,7% vs 6,1% | 0,0% vs 5,8% |
| inflacao | 61 | 8,8% vs 3,7% | 44,8% vs 4,3% | 31,6% vs 6,6% | 0,0% vs 5,5% |
| reservas | 202 | 9,8% vs 3,4% | 17,7% vs 3,8% | 21,3% vs 6,0% | 0,8% vs 5,8% |
| servico_divida | 84 | 10,8% vs 3,6% | 7,2% vs 4,6% | 16,1% vs 6,6% | 11,5% vs 5,3% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,60 | 0,62 | 0,32 |
| B | 0,62 | 0,76 | 0,67 | 0,46 |
| C | 0,68 | 0,62 | 0,59 | 0,31 |
| D | 0,65 | 0,51 | 0,58 | 0,58 |
| E | 0,58 | 0,60 | 0,58 | 0,17 |
| F1 | 0,66 | 0,66 | 0,66 | 0,30 |
| F2 | 0,68 | 0,72 | 0,71 | 0,27 |
| G | 0,47 | 0,42 | 0,44 | 0,75 |
| H | — | — | — | — |
| Fit share | 0,51 | 0,48 | 0,49 | 0,48 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 878 | 20 | 0,78 |
| medio alto | 730 | 74 | 0,60 |
| medio baixo | 628 | 41 | 0,66 |
| baixo | 231 | 33 | 0,53 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Netherlands | 2007 | 95,7 | Forte | Crise bancária |
| Sweden | 2006 | 93,6 | Moderado | Crise bancária |
| Switzerland | 2007 | 92,9 | Forte | Crise bancária |
| Denmark | 2006 | 92,7 | Moderado | Crise bancária |
| Austria | 2007 | 92,2 | Forte | Crise bancária |
| Germany | 2007 | 90,2 | Forte | Crise bancária |
| Slovenia | 2006 | 88,7 | Forte | Crise bancária |
| Russian Federation | 2021 | 86,7 | Forte | Default soberano |
| United Kingdom | 2005 | 86,4 | Forte | Crise bancária |
| Luxembourg | 2006 | 86,0 | Forte | Crise bancária |
| Belgium | 2007 | 85,9 | Forte | Crise bancária |
| France | 2006 | 84,8 | Forte | Crise bancária |
| Russian Federation | 2012 | 83,8 | Forte | Crise cambial |
| Ireland | 2005 | 82,8 | Moderado | Crise bancária |
| Russian Federation | 2007 | 81,9 | Forte | Crise bancária |
| Colombia | 2013 | 78,9 | Forte | Crise cambial |
| United States | 2006 | 78,8 | Forte | Crise bancária |
| Azerbaijan | 2013 | 78,5 | Forte | Crise cambial |
| Argentina | 2011 | 77,5 | Forte | Crise cambial |
| Mongolia | 2006 | 76,5 | Forte | Crise bancária |
| Belarus | 2019 | 76,2 | Forte | Default soberano |
| Kazakhstan | 2014 | 76,1 | Forte | Crise cambial |
| Suriname | 2013 | 75,9 | Forte | Crise cambial |
| Italy | 2006 | 74,3 | Moderado | Crise bancária |
| Uzbekistan | 2015 | 72,9 | Moderado | Crise cambial |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Fiji | 2005, 2006, 2008, 2021 | 59,9 |
| Burundi | 2005, 2019, 2020 | 35,0 |
| Kazakhstan | 2005, 2007, 2008 | 62,9 |
| Ethiopia | 2008, 2012, 2017 | 42,0 |
| Mongolia | 2008, 2017, 2018 | 62,6 |
| St. Lucia | 2007, 2008 | 60,9 |
| Maldives | 2007, 2008 | 54,9 |
| Hungary | 2008, 2009 | 66,8 |
| Mauritania | 2008, 2009 | 23,1 |
| Armenia | 2013, 2020 | 50,9 |
| Pakistan | 2013, 2018 | 37,8 |
| Lebanon | 2015, 2016 | 43,5 |
| Bahrain | 2016, 2017 | 62,1 |
| Lao PDR | 2017, 2018 | 43,5 |
| Japan | 2020, 2021 | 76,2 |
| United States | 2020, 2021 | 69,8 |
| United Kingdom | 2007 | 79,5 |
| Denmark | 2008 | 81,0 |
| Spain | 2008 | 63,3 |
| Greece | 2008 | 53,5 |

