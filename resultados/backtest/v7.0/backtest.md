# Backtest do método v7.0 — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 3211 observações país-ano · 193 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2841 | 109 | 3,8% | **0,75** | 0,70–0,80 |
| Crise cambial | 2005–2021 | 3060 | 142 | 4,6% | **0,72** | 0,67–0,77 |
| Default ou cambial | 2005–2021 | 2742 | 185 | 6,7% | **0,72** | 0,68–0,77 |
| Crise bancária | 2005–2014 | 1797 | 85 | 4,7% | **0,25** | 0,21–0,29 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,77 (52 crises) | 0,74 (57 crises) |
| Crise cambial | 0,62 (81 crises) | 0,84 (61 crises) |
| Default ou cambial | 0,67 (101 crises) | 0,78 (84 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,0% (0/532) | 0,9% (5/546) | 0,8% (4/532) | 14,6% (41/281) |
| Moderado | 2,6% (28/1078) | 2,8% (31/1119) | 5,3% (56/1065) | 4,9% (33/668) |
| Intermédio | 3,7% (31/839) | 4,1% (38/927) | 6,5% (52/800) | 1,3% (8/607) |
| Frágil | 10,6% (34/322) | 11,8% (46/389) | 18,3% (54/295) | 1,4% (3/208) |
| Crítico | 22,9% (16/70) | 27,8% (22/79) | 38,0% (19/50) | 0,0% (0/33) |

- **Default soberano:** os países Frágeis/Críticos tiveram 7,3 vezes mais crises do que os Fortes/Moderados (12,8% contra 1,7%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 6,7 vezes mais crises do que os Fortes/Moderados (14,5% contra 2,2%).

### Vetos macro e alertas: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| divida | 484 | 9,1% vs 3,0% | 7,6% vs 4,2% | 11,4% vs 6,1% | 0,0% vs 5,1% |
| emp | 49 | 5,6% vs 3,8% | 10,0% vs 4,6% | 7,1% vs 6,7% | 0,0% vs 4,8% |
| inflacao | 87 | 12,5% vs 3,7% | 41,5% vs 4,1% | 43,5% vs 6,4% | 0,0% vs 4,8% |
| reservas | 207 | 9,2% vs 3,6% | 23,3% vs 3,5% | 23,0% vs 6,0% | 0,8% vs 5,0% |
| servico_divida | 84 | 10,8% vs 3,7% | 7,2% vs 4,6% | 16,1% vs 6,6% | 11,5% vs 4,6% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,60 | 0,63 | 0,31 |
| B | 0,66 | 0,75 | 0,68 | 0,41 |
| C | 0,69 | 0,63 | 0,61 | 0,31 |
| D | 0,66 | 0,57 | 0,61 | 0,57 |
| E | 0,60 | 0,63 | 0,60 | 0,18 |
| F1 | 0,69 | 0,67 | 0,68 | 0,26 |
| F2 | 0,71 | 0,74 | 0,74 | 0,27 |
| G | 0,47 | 0,42 | 0,44 | 0,75 |
| H | 0,61 | 0,67 | 0,65 | 0,20 |
| Fit share | 0,48 | 0,42 | 0,46 | 0,48 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 1029 | 23 | 0,82 |
| medio alto | 815 | 79 | 0,64 |
| medio baixo | 635 | 42 | 0,68 |
| baixo | 263 | 41 | 0,59 |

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
| St. Kitts and Nevis | 2007 | 77,0 | Moderado | Default soberano |
| Argentina | 2011 | 76,3 | Forte | Crise cambial |
| Mongolia | 2006 | 75,5 | Forte | Crise bancária |
| Colombia | 2013 | 74,4 | Moderado | Crise cambial |
| Spain | 2005 | 74,0 | Moderado | Crise bancária |
| Italy | 2007 | 73,3 | Moderado | Crise bancária |
| Portugal | 2007 | 72,8 | Moderado | Crise bancária |
| Suriname | 2013 | 72,6 | Moderado | Crise cambial |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2015, 2016, 2017, 2018, 2019, 2020, 2021 | 55,1 |
| Burundi | 2005, 2019, 2020 | 34,4 |
| Eritrea | 2006, 2007, 2008 | 22,3 |
| Ethiopia | 2008, 2012, 2017 | 37,9 |
| Mongolia | 2008, 2017, 2018 | 64,2 |
| Pakistan | 2013, 2018 | 35,2 |
| Lebanon | 2015, 2016 | 47,7 |
| Lao PDR | 2017, 2018 | 42,8 |
| Viet Nam | 2010 | 57,5 |
| Maldives | 2011 | 58,0 |
| Yemen, Rep. | 2015 | 24,6 |
| Liberia | 2019 | 36,2 |
| Dominican Republic | 2020 | 56,4 |
| Montenegro | 2020 | 53,6 |

