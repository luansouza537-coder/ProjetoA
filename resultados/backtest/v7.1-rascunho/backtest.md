# Backtest do método v7.1-rascunho — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 2888 observações país-ano · 177 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2590 | 97 | 3,7% | **0,74** | 0,68–0,80 |
| Crise cambial | 2005–2021 | 2754 | 128 | 4,6% | **0,68** | 0,63–0,74 |
| Default ou cambial | 2005–2021 | 2496 | 168 | 6,7% | **0,69** | 0,64–0,73 |
| Crise bancária | 2005–2014 | 1597 | 85 | 5,3% | **0,27** | 0,22–0,32 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,76 (42 crises) | 0,72 (55 crises) |
| Crise cambial | 0,58 (76 crises) | 0,83 (52 crises) |
| Default ou cambial | 0,63 (91 crises) | 0,74 (77 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,8% (5/634) | 1,4% (9/639) | 2,1% (13/632) | 9,4% (31/331) |
| Moderado | 2,9% (23/793) | 3,2% (26/814) | 5,5% (42/769) | 3,7% (18/493) |
| Intermédio | 3,2% (24/754) | 4,3% (35/815) | 7,1% (51/723) | 3,9% (21/534) |
| Frágil | 9,1% (29/317) | 10,9% (42/386) | 14,5% (43/296) | 5,9% (12/202) |
| Crítico | 17,4% (16/92) | 16,0% (16/100) | 25,0% (19/76) | 8,1% (3/37) |

- **Default soberano:** os países Frágeis/Críticos tiveram 5,6 vezes mais crises do que os Fortes/Moderados (11,0% contra 2,0%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 5,0 vezes mais crises do que os Fortes/Moderados (11,9% contra 2,4%).

### Vetos macro e alertas: taxa de crise quando acionados

| Veto | País-anos acionado | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|---|
| boom_credito | 250 | 2,5% vs 3,9% | 4,0% vs 4,7% | 6,6% vs 6,7% | 19,8% vs 3,6% |
| crise_bancaria | 29 | 6,9% vs 3,7% | 7,4% vs 4,6% | 11,1% vs 6,7% | — |
| divida | 425 | 9,3% vs 2,9% | 7,9% vs 4,1% | 11,3% vs 6,1% | 0,0% vs 5,7% |
| inflacao | 61 | 9,1% vs 3,7% | 44,8% vs 4,2% | 31,6% vs 6,5% | 0,0% vs 5,4% |
| reservas | 196 | 9,2% vs 3,4% | 18,3% vs 3,8% | 20,6% vs 6,0% | 0,9% vs 5,7% |
| servico_divida | 84 | 10,8% vs 3,6% | 7,2% vs 4,6% | 16,1% vs 6,5% | 11,5% vs 5,2% |

*Taxa com o veto acionado vs taxa sem ele.*

## 3. Que blocos antecipam melhor?

AUC de cada bloco sozinho (só país-anos com o bloco calculado). Um bloco perto de 0,5 não ajuda a prever crises — o que não quer dizer que não meça robustez noutro sentido.

| Bloco | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| A | 0,68 | 0,60 | 0,62 | 0,32 |
| B | 0,62 | 0,75 | 0,66 | 0,46 |
| C | 0,68 | 0,61 | 0,59 | 0,31 |
| D | 0,65 | 0,51 | 0,58 | 0,59 |
| E | 0,56 | 0,62 | 0,58 | 0,18 |
| F1 | 0,66 | 0,66 | 0,66 | 0,30 |
| F2 | 0,68 | 0,72 | 0,71 | 0,27 |
| G | 0,47 | 0,41 | 0,44 | 0,75 |
| H | — | — | — | — |
| Fit share | 0,47 | 0,49 | 0,48 | 0,48 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 895 | 20 | 0,78 |
| medio alto | 740 | 74 | 0,60 |
| medio baixo | 629 | 41 | 0,65 |
| baixo | 232 | 33 | 0,52 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Netherlands | 2007 | 95,9 | Forte | Crise bancária |
| Sweden | 2006 | 94,2 | Moderado | Crise bancária |
| Switzerland | 2007 | 92,9 | Forte | Crise bancária |
| Denmark | 2006 | 92,9 | Moderado | Crise bancária |
| Austria | 2007 | 92,5 | Forte | Crise bancária |
| Germany | 2007 | 91,2 | Forte | Crise bancária |
| Slovenia | 2005 | 89,2 | Forte | Crise bancária |
| Russian Federation | 2021 | 87,2 | Forte | Default soberano |
| Belgium | 2007 | 86,8 | Forte | Crise bancária |
| United Kingdom | 2005 | 86,7 | Forte | Crise bancária |
| France | 2006 | 86,2 | Forte | Crise bancária |
| Luxembourg | 2006 | 85,9 | Forte | Crise bancária |
| Russian Federation | 2012 | 84,7 | Forte | Crise cambial |
| Ireland | 2005 | 83,3 | Moderado | Crise bancária |
| Russian Federation | 2007 | 82,3 | Forte | Crise bancária |
| United States | 2006 | 79,2 | Forte | Crise bancária |
| Colombia | 2013 | 79,0 | Forte | Crise cambial |
| Argentina | 2011 | 78,6 | Forte | Crise cambial |
| Kazakhstan | 2014 | 77,4 | Forte | Crise cambial |
| Suriname | 2013 | 76,9 | Forte | Crise cambial |
| Belarus | 2019 | 76,7 | Forte | Default soberano |
| Italy | 2006 | 75,5 | Forte | Crise bancária |
| Azerbaijan | 2013 | 75,5 | Forte | Crise cambial |
| Iceland | 2007 | 75,2 | Moderado | Crise bancária |
| Iceland | 2007 | 75,2 | Moderado | Crise cambial |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2016, 2017, 2018, 2019, 2020, 2021 | 62,5 |
| Fiji | 2005, 2006, 2008, 2021 | 60,1 |
| Burundi | 2005, 2019, 2020 | 32,6 |
| Kazakhstan | 2005, 2007, 2008 | 64,2 |
| Ethiopia | 2008, 2012, 2017 | 39,4 |
| Mongolia | 2008, 2017, 2018 | 62,2 |
| Maldives | 2007, 2008 | 57,0 |
| Hungary | 2008, 2009 | 68,3 |
| Mauritania | 2008, 2009 | 23,2 |
| Armenia | 2013, 2020 | 52,6 |
| Pakistan | 2013, 2018 | 36,4 |
| Lebanon | 2015, 2016 | 46,2 |
| Lao PDR | 2017, 2018 | 41,4 |
| Japan | 2020, 2021 | 76,9 |
| United States | 2020, 2021 | 70,8 |
| United Kingdom | 2007 | 80,2 |
| Denmark | 2008 | 81,6 |
| Spain | 2008 | 65,5 |
| Greece | 2008 | 55,3 |
| Ireland | 2008 | 68,4 |

