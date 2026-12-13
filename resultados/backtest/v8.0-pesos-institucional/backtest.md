# Backtest do método v8.0-pesos-institucional — 2005–2021

Para cada país e ano *t* calcula-se o score só com dados até *t* e verifica-se se começa uma crise nos 3 anos seguintes (*t*+1 … *t*+3). Só contam crises novas (o país sai da amostra desse tipo se teve um início do mesmo tipo em *t*−2 … *t*, ou se já está em default). Mede-se o score sem os vetos existenciais e a classe após os vetos macro.

Amostra: 3205 observações país-ano · 193 países.

> **Limites.** As séries são as revistas de hoje, não as que se conheciam na altura, e alguns dados de *t* só saem em *t*+1: o resultado é um pouco otimista. As crises bancárias só existem até 2017 e os defaults até 2024; cada tipo é avaliado só nos anos em que a janela cabe na cobertura. Os anos seguidos do mesmo país não são independentes, por isso os intervalos de confiança são aproximados (estreitos demais).

## 1. O score separa os países com crise dos outros?

AUC = probabilidade de um país-ano sem crise ter score mais alto do que um com crise (0,5 = acaso; 0,7 = útil; 0,8+ = bom).

| Crise nos 3 anos seguintes | Anos *t* | Obs. | Com crise | Taxa base | AUC do score | IC 95% |
|---|---|---|---|---|---|---|
| Default soberano | 2005–2021 | 2835 | 108 | 3,8% | **0,73** | 0,67–0,78 |
| Crise cambial | 2005–2021 | 3054 | 142 | 4,6% | **0,72** | 0,68–0,77 |
| Default ou cambial | 2005–2021 | 2736 | 184 | 6,7% | **0,72** | 0,68–0,76 |
| Crise bancária | 2005–2014 | 1794 | 85 | 4,7% | **0,23** | 0,19–0,27 |

**Por período** (calibrar com o 1.º, confirmar com o 2.º):

| Crise | AUC 2005–2014 | AUC 2015–2021 |
|---|---|---|
| Default soberano | 0,75 (51 crises) | 0,71 (57 crises) |
| Crise cambial | 0,64 (81 crises) | 0,83 (61 crises) |
| Default ou cambial | 0,67 (100 crises) | 0,78 (84 crises) |

## 2. Taxa de crise por classe

Percentagem de país-anos de cada classe que tiveram uma crise nova nos 3 anos seguintes.

| Classe | Default soberano | Crise cambial | Default ou cambial | Crise bancária |
|---|---|---|---|---|
| Forte | 0,2% (1/556) | 0,7% (4/559) | 0,9% (5/556) | 17,3% (52/301) |
| Moderado | 2,2% (21/940) | 2,6% (26/992) | 4,6% (43/930) | 3,0% (18/593) |
| Intermédio | 4,4% (36/824) | 4,1% (36/879) | 7,3% (57/786) | 1,6% (9/554) |
| Frágil | 7,3% (31/426) | 9,7% (50/513) | 14,1% (56/396) | 2,0% (6/294) |
| Crítico | 21,3% (19/89) | 23,4% (26/111) | 33,8% (23/68) | 0,0% (0/52) |

- **Default soberano:** os países Frágeis/Críticos tiveram 6,6 vezes mais crises do que os Fortes/Moderados (9,7% contra 1,5%).
- **Crise cambial:** os países Frágeis/Críticos tiveram 6,3 vezes mais crises do que os Fortes/Moderados (12,2% contra 1,9%).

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
| H | 0,61 | 0,68 | 0,66 | 0,20 |
| Fit share | 0,46 | 0,41 | 0,44 | 0,51 |

## 4. Por grupo de rendimento (default ou cambial)

| Grupo | Obs. | Com crise | AUC |
|---|---|---|---|
| alto | 1033 | 23 | 0,77 |
| medio alto | 805 | 78 | 0,64 |
| medio baixo | 635 | 42 | 0,70 |
| baixo | 263 | 41 | 0,57 |

## 5. Os maiores erros

### Crises que o método não viu (classe Forte ou Moderado no ano anterior à crise)

| País | Ano *t* | Score | Classe | Crise |
|---|---|---|---|---|
| Sweden | 2006 | 94,4 | Forte | Crise bancária |
| Denmark | 2006 | 92,0 | Forte | Crise bancária |
| Ireland | 2005 | 90,4 | Forte | Crise bancária |
| Netherlands | 2007 | 90,1 | Forte | Crise bancária |
| Austria | 2007 | 90,1 | Forte | Crise bancária |
| Germany | 2007 | 89,0 | Forte | Crise bancária |
| Luxembourg | 2006 | 88,6 | Forte | Crise bancária |
| Switzerland | 2006 | 88,3 | Forte | Crise bancária |
| France | 2006 | 88,2 | Forte | Crise bancária |
| United Kingdom | 2005 | 88,2 | Forte | Crise bancária |
| Belgium | 2007 | 87,5 | Forte | Crise bancária |
| Iceland | 2005 | 84,5 | Moderado | Crise bancária |
| Iceland | 2005 | 84,5 | Moderado | Crise cambial |
| Slovenia | 2005 | 84,1 | Forte | Crise bancária |
| United States | 2006 | 84,0 | Forte | Crise bancária |
| Cyprus | 2008 | 81,9 | Forte | Crise bancária |
| Brazil | 2012 | 79,6 | Forte | Crise cambial |
| Latvia | 2006 | 77,8 | Forte | Crise bancária |
| Spain | 2006 | 77,8 | Forte | Crise bancária |
| Italy | 2006 | 77,3 | Forte | Crise bancária |
| Hungary | 2005 | 77,2 | Forte | Crise bancária |
| Portugal | 2007 | 76,4 | Forte | Crise bancária |
| Cyprus | 2010 | 75,3 | Forte | Default soberano |
| Barbados | 2021 | 74,7 | Moderado | Default soberano |
| Greece | 2006 | 74,7 | Moderado | Crise bancária |

### Alarmes sem crise (classe Crítico, nenhuma crise nos 3 anos seguintes)

| País | Anos | Score médio |
|---|---|---|
| Bahrain | 2015, 2016, 2017, 2018, 2019, 2020, 2021 | 47,5 |
| Eritrea | 2005, 2006, 2007, 2008, 2017 | 19,9 |
| Yemen, Rep. | 2011, 2012, 2013, 2014, 2015 | 21,6 |
| Ethiopia | 2008, 2012, 2016, 2017 | 33,5 |
| Mongolia | 2008, 2017, 2018, 2019 | 65,5 |
| Lao PDR | 2015, 2016, 2017, 2018 | 37,3 |
| Burundi | 2005, 2019, 2020 | 28,4 |
| Pakistan | 2013, 2018 | 33,1 |
| Lebanon | 2015, 2016 | 42,1 |
| Afghanistan | 2005 | 24,8 |
| Viet Nam | 2010 | 52,6 |
| Maldives | 2011 | 56,3 |
| Gambia, The | 2014 | 23,4 |
| Liberia | 2019 | 36,6 |
| Armenia | 2020 | 58,1 |
| Colombia | 2020 | 50,8 |
| Dominican Republic | 2020 | 56,7 |
| Montenegro | 2020 | 53,8 |

