# Backtest 2005–2021: conclusões

Relatórios completos: `resultados/backtest/v6.7/backtest.md` e `resultados/backtest/v7.0-rascunho/backtest.md`
(gerados por `python -m pipeline backtest`). Painel país-ano em `painel.csv` de cada pasta.

## O que funciona

- **O score antecipa defaults e crises cambiais.** AUC 0,75 para default soberano e 0,69 para crise cambial
  nos 3 anos seguintes (0,5 = acaso). É um nível comparável ao de indicadores de alerta usados na literatura,
  com a ressalva de que aqui os dados são os revistos de hoje.
- **As classes têm significado.** Taxa de default ou crise cambial nos 3 anos seguintes:
  Forte 2,9% · Moderado 5,2% · Intermédio 7,7% · Frágil 18,1% · Crítico 40,0%. A taxa sobe em todos os degraus.
- **Os países Frágeis/Críticos tiveram cerca de 7 vezes mais defaults** do que os Fortes/Moderados.
- Os blocos que mais antecipam são **B (preços e moeda)** e **F2 (qualidade institucional)**, seguidos de F1, A e C.

## O que não funciona

- **Crises bancárias: AUC 0,32 — o score aponta ao contrário.** 64 das 85 observações com crise são de
  países de rendimento alto (a vaga de 2007–08: Suécia, Países Baixos, Dinamarca, Irlanda, Reino Unido, EUA…).
  O método mede robustez estrutural, e as crises bancárias dos países ricos nascem do ciclo de crédito,
  que o método não mede. É o argumento empírico para o **credit gap** e o **capital bancário** do rascunho v7.
- **Bloco G (demografia) tem AUC abaixo de 0,5.** Os países envelhecidos, que o bloco penaliza, são os que
  menos entram em default. O bloco pode medir um risco de longo prazo real, mas não antecipa crises a 3 anos.
- **O fit share não prevê nada (≈0,48).** Bom sinal: o score não está a ser puxado pela quantidade de dados.

## Rascunho v7 contra v6.7

O v7 sai **ligeiramente pior** (default 0,73 contra 0,75; cambial 0,64 contra 0,69), sobretudo porque retira
F2 do score de Robustez para o construto de Coesão — e F2 é dos blocos mais preditivos. Os indicadores novos
do v7 (credit gap, capital bancário, necessidades de financiamento) ainda não estão no pipeline, por isso
o v7 ainda não pôde mostrar o que vale.

## Recomendações

1. **Manter F2 no score de Robustez** no v7 (ou pelo menos governança e Estado de direito).
2. **Automatizar credit gap e capital bancário** antes de decidir os pesos do v7 — é a única forma de
   o método passar a ver crises bancárias.
3. **Não reajustar pesos com base só neste teste.** Retirar G e dobrar F2 sobe o AUC de 0,69 para 0,72,
   mas é um ganho pequeno, medido na mesma amostra (risco de sobreajuste). Rever G conceptualmente:
   separá-lo como sinal de longo prazo pode fazer mais sentido do que cortá-lo.
4. Repetir o backtest a cada nova versão do método e sempre que entrar uma fonte nova.

## Limites

Séries revistas (não as da altura), alguns dados de *t* só publicados em *t*+1, crises bancárias só até 2017,
anos seguidos do mesmo país não independentes (intervalos de confiança estreitos demais), e as regras de
default e de crise cambial são as da base de eventos deste projeto (ver README).
