# Backtest 2005–2021: conclusões

Relatórios completos em `resultados/backtest/<versão>/backtest.md` (gerados por `python -m pipeline backtest
--config ...`), com o painel país-ano em `painel.csv`. Versões testadas: v6.7, v7.0-rascunho e v7.1-rascunho.

## 1. A v6.7 antecipa defaults e crises cambiais

| Crise nos 3 anos seguintes | AUC v6.7 | 2005–2014 | 2015–2021 |
|---|---|---|---|
| Default soberano | **0,75** | 0,75 | 0,74 |
| Crise cambial | **0,69** | 0,59 | 0,81 |
| Default ou cambial | **0,69** | 0,63 | 0,76 |
| Crise bancária | **0,32** | — | — |

(0,5 = acaso; 0,7 = útil; 0,8+ = bom.) O resultado do default é estável nos dois períodos.

Taxa de default ou crise cambial nos 3 anos seguintes, por classe: Forte 2,9% · Moderado 5,2% · Intermediário 7,7% ·
Frágil 18,1% · Crítico 40,0%. Os países Frágeis/Críticos tiveram cerca de 7 vezes mais defaults do que os
Fortes/Moderados.

**Todos os vetos macro se confirmam:** com o veto acionado, a taxa de crise sobe — inflação > 25% (crise cambial
47% contra 4%), reservas baixas (cambial 18% contra 4%), dívida acima do limiar e crescente (default 9% contra 3%),
serviço da dívida > 40% das exportações (default 11% contra 4%).

## 2. O que falhava

- **Crises bancárias (AUC 0,32).** 64 das 85 observações com crise são de países ricos na vaga de 2007–08.
  O método mede robustez estrutural e não via o ciclo de crédito.
- **Bloco G (demografia), AUC 0,44.** Os países envelhecidos, que o bloco penaliza, são os que menos entram em
  default. Pode medir um risco real de longo prazo, mas não antecipa crises a 3 anos.
- **v7.0-rascunho pior do que a v6.7** (default ou cambial 0,65 contra 0,69), porque tirava o F2 do score de
  Robustez — e o F2 é dos blocos mais preditivos (0,72).

## 3. O que foi acrescentado

- **Credit gap** (crédito privado/PIB menos a tendência HP unilateral, λ = 1562,5, o equivalente anual do λ do BIS),
  calculado só com os anos até *t*. Séries do Banco Mundial desde 1980, completadas com a GFDD antes de 2001 nos
  países do euro. Disponível para 186 países.
- **Capital bancário / ativos** (Banco Mundial FB.BNK.CAPA.ZS) — cobertura curta antes de 2008.
- **v7.1-rascunho** (`config/v7.1-rascunho.yaml`), que herda o v7 e:
  1. devolve o F2 ao score de Robustez (a Coesão fica com H e os normativos sociais de E);
  2. reporta o bloco G como **sinal de longo prazo**, ao lado do score, sem classificar;
  3. cria o veto macro **boom de crédito**: credit gap > 10 p.p. (o limite superior do BIS para a reserva
     contracíclica — limiar externo, não ajustado aos dados).

## 4. Resultado

| | v6.7 | v7.0 | v7.1 |
|---|---|---|---|
| AUC default | 0,75 | 0,73 | **0,75** |
| AUC crise cambial | **0,69** | 0,64 | 0,68 |
| AUC default ou cambial | **0,69** | 0,65 | **0,69** |
| Default ou cambial em 3 anos: Forte → Crítico | 2,9% → 40% | 3,4% → 41% | **1,7%** → 27% |
| Crise bancária com boom de crédito vs sem | — | — | **20,2% vs 3,7%** |

- **O credit gap sozinho antecipa crises bancárias com AUC 0,78**, o nível da literatura do BIS. Diluído na média
  do bloco B perde-se; como veto funciona: o boom de crédito foi acionado antes das crises da Irlanda, Espanha,
  Islândia, Dinamarca, Suécia, Chipre, Grécia, Eslovênia, Letônia, Hungria, Cazaquistão, Mongólia e Ucrânia.
- A v7.1 recupera o nível da v6.7 nos defaults e torna a classe Forte mais confiável
  (1,7% de crises em 3 anos contra 2,9%).
- O AUC do score para crises bancárias continua baixo: o score mede robustez estrutural e os países ricos
  continuam a ter score alto. **A crise bancária é vista pelo veto, não pelo score** — é assim que deve ser lida.
- O boom de crédito dá falsos alarmes (130 país-anos sem crise em 246): é um alerta de risco, não uma previsão.

## 5. Recomendações

1. **Adotar as três mudanças da v7.1** na v7 final.
2. Não reajustar pesos com base neste teste: as mudanças da v7.1 foram motivadas por este mesmo backtest, por isso
   o resultado da v7.1 é dentro da amostra. O limiar do boom de crédito vem do BIS, não dos dados.
3. Automatizar os indicadores que faltam (Freedom House, RSF, HHI de exportações, EMP) e repetir o backtest.
4. Rever o crédito malparado (NPL): tem pouca cobertura antes de 2010.

## Limites

Séries revistas (não as da altura); alguns dados de *t* só são publicados em *t*+1; crises bancárias só até 2017;
anos seguidos do mesmo país não independentes (intervalos de confiança estreitos demais); regras de default e de
crise cambial da base de eventos deste projeto (ver README).
