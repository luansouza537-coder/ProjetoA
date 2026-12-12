# Backtest do método v7.0-rascunho — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 2826 observações país-ano · 175 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2555 | 94 | 3,7% | **0,73** | 0,67–0,79 |
| Crise cambial | 2005–2021 | 2696 | 128 | 4,7% | **0,64** | 0,58–0,69 |
| Default ou cambial | 2005–2021 | 2464 | 168 | 6,8% | **0,65** | 0,60–0,69 |
| Crise bancária | 2005–2014 | 1560 | 85 | 5,4% | **0,37** | 0,31–0,43 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,76 (40 crises) | 0,71 (54 crises) |
| Crise cambial | 0,53 (76 crises) | 0,78 (52 crises) |
| Default ou cambial | 0,59 (91 crises) | 0,71 (77 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,6% (4/643) | 2,9% (19/647) | 3,4% (22/638) | 10,2% (37/364) |
| Moderado | 2,8% (27/972) | 3,0% (30/1004) | 5,1% (48/948) | 3,9% (24/617) |
| Intermédio | 4,1% (28/680) | 4,5% (33/730) | 7,9% (51/644) | 5,2% (23/443) |
| Frágil | 10,6% (22/208) | 12,3% (31/253) | 16,2% (32/197) | 0,9% (1/116) |
| Crítico | 25,0% (13/52) | 24,2% (15/62) | 40,5% (15/37) | 0,0% (0/20) |

- **Default soberano:** os países Frágeis/Críticos tiveram 7,0 vezes mais crises do que os Fortes/Moderados (13,5% contra 1,9%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 4,9 vezes mais crises do que os Fortes/Moderados (14,6% contra 3,0%).

### Vetos macro: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| crise_bancaria | 29 | 6,9% vs 3,6% | 7,4% vs 4,7% | 11,1% vs 6,8% | — |
| divida | 402 | 9,6% vs 2,8% | 8,4% vs 4,2% | 11,7% vs 6,1% | 0,0% vs 5,8% |
| inflacao | 58 | 0,0% vs 3,7% | 44,8% vs 4,3% | 31,6% vs 6,6% | 0,0% vs 5,5% |
| reservas | 201 | 9,8% vs 3,3% | 17,8% vs 3,8% | 21,3% vs 6,0% | 0,8% vs 5,8% |
| servico_divida | 84 | 10,8% vs 3,5% | 7,2% vs 4,7% | 16,1% vs 6,6% | 11,5% vs 5,3% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,67 | 0,60 | 0,62 | 0,32 |
| B | 0,60 | 0,75 | 0,67 | 0,46 |
| C | 0,68 | 0,62 | 0,59 | 0,31 |
| D | 0,66 | 0,51 | 0,58 | 0,58 |
| E | 0,58 | 0,60 | 0,58 | 0,17 |
| F1 | 0,66 | 0,65 | 0,66 | 0,30 |
| F2 | 0,67 | 0,72 | 0,71 | 0,27 |
| G | 0,48 | 0,42 | 0,44 | 0,75 |
| H | — | — | — | — |
| Fit share | 0,49 | 0,49 | 0,49 | 0,46 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 878 | 20 | 0,70 |
| medio alto | 730 | 74 | 0,56 |
| medio baixo | 625 | 41 | 0,64 |
| baixo | 231 | 33 | 0,53 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Netherlands | 2007 | 88,6 | Forte | Crise bancária |
| Sweden | 2006 | 88,0 | Forte | Crise bancária |
| Denmark | 2006 | 86,9 | Forte | Crise bancária |
| Azerbaijan | 2013 | 86,0 | Forte | Crise cambial |
| Russian Federation | 2012 | 84,9 | Forte | Crise cambial |
| Colombia | 2013 | 84,2 | Forte | Crise cambial |
| Russian Federation | 2021 | 84,1 | Forte | Default soberano |
| Switzerland | 2007 | 82,4 | Forte | Crise bancária |
| Kazakhstan | 2014 | 81,3 | Forte | Crise cambial |
| Uzbekistan | 2015 | 81,3 | Forte | Crise cambial |
| Belgium | 2007 | 81,0 | Forte | Crise bancária |
| Austria | 2007 | 81,0 | Forte | Crise bancária |
| United Kingdom | 2005 | 81,0 | Forte | Crise bancária |
| Ireland | 2005 | 80,8 | Forte | Crise bancária |
| Mongolia | 2006 | 80,3 | Forte | Crise bancária |
| France | 2006 | 79,8 | Forte | Crise bancária |
| Argentina | 2011 | 79,7 | Forte | Crise cambial |
| Ecuador | 2017 | 79,7 | Forte | Default soberano |
| Germany | 2007 | 78,6 | Forte | Crise bancária |
| Luxembourg | 2006 | 78,5 | Forte | Crise bancária |
| Suriname | 2013 | 78,4 | Forte | Crise cambial |
| Russian Federation | 2007 | 78,0 | Forte | Crise bancária |
| Slovenia | 2006 | 77,4 | Forte | Crise bancária |
| Turkiye | 2015 | 76,7 | Forte | Crise cambial |
| Kazakhstan | 2006 | 76,1 | Forte | Crise bancária |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Burundi | 2005, 2019, 2020 | 41,3 |
| Ethiopia | 2008, 2012, 2017 | 47,4 |
| Mongolia | 2008, 2017, 2018 | 65,8 |
| Pakistan | 2013, 2018 | 42,6 |
| Lebanon | 2015, 2016 | 51,1 |
| Bahrain | 2016, 2017 | 68,2 |
| Lao PDR | 2017, 2018 | 52,9 |
| Greece | 2008 | 47,0 |
| Hungary | 2008 | 55,9 |
| Kazakhstan | 2008 | 72,5 |
| Dominican Republic | 2020 | 55,0 |
| Montenegro | 2020 | 51,0 |

