# Congelamento da v8.1 e teste com anos novos

Escrito em 14 de dezembro de 2026, **antes** de olhar qualquer resultado deste teste. A data e o conteúdo ficam
registrados no histórico do repositório (o commit que acrescenta este arquivo). O resultado será publicado qualquer que
seja, inclusive se for ruim.

## Por que

O método foi afinado com o teste histórico de 2005 a 2021 e depois avaliado nesses mesmos anos. Por isso o AUC de 0,72
é otimista. A única forma de saber quanto vale de verdade é aplicar o método, sem mudar nada, a anos que ele ainda não
viu.

## 1. O que fica congelado

- **A fórmula da v8.1**: `config/v8.1.yaml` (com as heranças) e o código que calcula a nota (`motor/`,
  `pipeline/montar.py`).
- **As notas publicadas para 2025**: cópia fixa em `resultados/congelado/v8.1-2025/resumo.csv` (igual ao
  `resultados/2025/resumo.csv` do commit deste documento). São as notas com os dados que se conheciam em dezembro de
  2026 — sem revisões posteriores, que é exatamente o que o teste histórico não tem. As atualizações de dados mudam o
  `resumo.csv` do ano, não esta cópia.

Continua permitido, sempre com registro:
- corrigir dados comprovadamente errados (`dados/correcoes.yaml`) e declarar eventos (`dados/eventos.yaml`);
- corrigir bugs. Se uma correção mudar alguma nota em mais de 0,1 ponto, fica descrita na página “O que mudou” e o teste
  usa as duas versões (a congelada e a corrigida), mostrando ambas;
- mudar a apresentação do site.

Uma mudança na fórmula vira **v9**, com a hipótese escrita antes de ser testada, e só pode ser afinada com os anos de
2005 a 2021. Enquanto este teste não terminar, a v8.1 continua sendo calculada ao lado da v9.

## 2. As crises que contam

As mesmas regras do teste histórico (ver README, “Base de eventos”), sem mudanças:

- **Calote da dívida**: início de um episódio novo de default pela regra do projeto sobre a base Bank of Canada / Bank
  of England (atrasos ao FMI, ou a credores privados externos ≥ 0,5% do PIB).
- **Forte desvalorização da moeda**: depreciação face ao dólar ≥ 30% num ano e ≥ 10 pontos acima da do ano anterior
  (Banco Mundial, PA.NUS.FCRF).
- **Crise principal**: qualquer uma das duas. As crises bancárias ficam de fora (a base termina em 2017); o índice de
  risco bancário será avaliado à parte se aparecer uma fonte nova.

Só contam crises **novas**: um país que já está em default no ano *t*, ou que teve um início de crise do mesmo tipo em
*t*−2 … *t*, sai da amostra desse tipo nesse ano.

## 3. Janela e amostras

Janela: crise que começa em *t*+1, *t*+2 ou *t*+3.

| Etapa | Ano da nota (*t*) | Dados da nota | Crises observadas | Leitura |
|---|---|---|---|---|
| A — retrospectiva | 2022, 2023, 2024 | revisados (como no teste histórico) | 2023 a 2027 | fora dos anos de ajuste, mas os anos já tinham acontecido quando a v8.1 foi feita |
| B — prospectiva | 2025 | os publicados em dez. 2026 (congelados) | 2026 a 2028 | o teste de verdade: nada disto era conhecido |

Cada etapa só é avaliada quando os 3 anos seguintes estiverem cobertos pelas fontes. Antes disso pode sair uma leitura
parcial, sempre marcada como parcial.

**Países sem nota** (dados insuficientes) ficam fora do AUC. Publica-se quantos são e quantas crises tiveram, para ver
se as crises estão se escondendo nos países sem dados.

## 4. Como se mede

Principal (decidido agora, não depois):
- **AUC da nota para a crise principal**, com intervalo de 95% por sorteio de países inteiros.

Secundários:
- AUC para calote e para desvalorização, separados;
- porcentagem de crises por classe (deve subir de Forte para Crítico);
- a mesma conta com só o **PIB per capita** (PPC) nos mesmos países e anos;
- a mesma conta com a **v6.7**, o método original, para ver se as versões seguintes acrescentaram algo.

## 5. O que conta como sucesso

Fixado antes de ver os dados:
- **Funciona**: AUC principal ≥ 0,65 **e** acima do PIB per capita na mesma amostra.
- **Inconclusivo**: AUC entre 0,55 e 0,65, ou intervalo de confiança que inclui 0,5. Com poucos anos haverá poucas
  crises (provavelmente 10 a 30), por isso o intervalo será largo — e isso será dito.
- **Não funciona**: AUC < 0,55. Nesse caso o site passa a dizer que a nota não antecipou crises fora da amostra.

Seja qual for o resultado, ele vai para a página “O método é confiável?” e para este documento, com a data.
