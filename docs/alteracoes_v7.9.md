# Alterações da v7.9 (face à v7.8)

**Critério.** O mesmo da v7.7: só entram dados com valores de 2022 ou mais recentes, que cubram pelo menos ~180
países e que se atualizem sozinhos numa fonte acessível ao pipeline (Banco Mundial, FMI, OIT, Our World in Data).
Além disso, **cada dado só fica na nota se o backtest 2005–2021 não piorar**. Testou-se a v7.9 completa e depois a
v7.9 sem cada uma das mudanças, uma de cada vez. Configuração: `config/v7.9.yaml`.

## Entram na nota

| Dado | Fonte | Países (último ano) | Onde | Escala |
|---|---|---|---|---|
| Emprego informal (% do emprego) | OIT (ILOSTAT `EMP_NIFL_SEX_RT_A`) | ~120 com o dado, os restantes com recurso (2025) | Trabalho › emprego, 40% (substitui o emprego vulnerável) | verde 30%, vermelho 60% |
| Refugiados que fugiram do país (% da população) | ACNUR via Our World in Data ÷ população (BM) | 205 (2025) | Capacidade do Estado, 5% | verde 1%, vermelho 10% |
| Igualdade de mulheres e homens na lei (0–100) | Banco Mundial (Women, Business and the Law) via OWID | 189 (2025) | Trabalho › igualdade de género, 30% | verde 90, vermelho 60 |

- **Emprego informal.** Até à v7.8 usava-se o emprego vulnerável (por conta própria ou familiar) como
  substituto da informalidade. A OIT publica a taxa de informalidade medida em inquéritos ao emprego. Onde não
  publica (EUA, Japão e outros), o emprego vulnerável continua como recurso, marcado «substituição».
- **Refugiados.** São um sinal de um Estado que deixou de proteger a sua população, e até agora só se mediam a
  guerra e os homicídios. Exemplos: Síria 19%, Ucrânia 13%, Sudão do Sul ~20%. Limitação: o ACNUR não conta como
  refugiados a maioria dos venezuelanos que saíram (contam como «outras pessoas com necessidade de proteção
  internacional»), e por isso a Venezuela aparece com 1,5%.
- **Igualdade na lei.** O índice mede se a lei permite às mulheres trabalhar, receber o mesmo salário, casar,
  ter filhos sem perder o emprego, gerir bens, herdar, abrir uma empresa e ter a mesma pensão. Antes só se mediam
  o poder político das mulheres e a participação no trabalho.

Pesos que mudam para abrir espaço:
- **Igualdade de género:** SIGI 35, participação feminina no trabalho 35 e igualdade na lei 30 (antes 50/50).
- **Capacidade do Estado:** a digitalização desce de 15 para 10 e os refugiados entram com 5.

## Contexto (fichas e CSV, sem entrar na nota)

- Peso de minérios, metais, alimentos e matérias-primas agrícolas nas exportações.
- Parte do rendimento do país que vai para quem trabalha (OIT).
- População com insegurança alimentar moderada ou grave (FAO).
- Inflação de dezembro a dezembro (FMI).

## Testados e postos de parte

| Mudança testada | Resultado no backtest | Decisão |
|---|---|---|
| Matérias-primas (sem combustíveis) na nota, 6% das Relações com o exterior | Pior: a AUC das Relações com o exterior desce de 0,593 para 0,588. Penalizava a Nova Zelândia e o Uruguai (~80% de exportações agrícolas), que não tiveram crises | Fica só como contexto |
| Estimativas modeladas da OIT como recurso para a pobreza extrema e os jovens sem trabalho nem estudos | Pior (AUC total −0,001) | Postas de parte |
| Retirar a liberdade de imprensa da RSF (a série do OWID parou em 2021) | Pior (AUC total −0,0014) | A RSF fica. Com a janela periódica (6 anos) e o aviso de dado antigo após 3 anos, sai sozinha em 2028 se não voltar a ser atualizada |
| Índice de desempenho logístico, desemprego do FMI, restrições judiciais ao governo (V-Dem) | — | Cobertura curta ou repetição de dados que já estão na nota |

## Backtest 2005–2021

AUC com três casas decimais (`resultados/backtest/v7.9/painel.csv`):

| | v7.8 | v7.9 |
|---|---|---|
| Default | 0,746 | 0,748 |
| Crise cambial | 0,711 | 0,712 |
| Default ou crise cambial | 0,713 | 0,715 |
| Default ou crise cambial em 3 anos: Fortes | 0,8% | 0,8% |
| Default ou crise cambial em 3 anos: Críticos | 35% | 35% |

As versões anteriores reproduzem-se sem mudanças: o painel da v7.8 é idêntico byte a byte.

## Efeito em 2025

- Nota média −0,1 pontos. A maior descida é de cerca de 2 pontos (Botsuana, Essuatíni, Domínica); a maior subida
  também é de cerca de 2 pontos (Tuvalu, Ilhas Marshall).
- Muda de classe a Jordânia, de Intermédio para Frágil (55,6 → 54,6), sobretudo pela igualdade na lei (62 em 100, perto do vermelho da escala, 60).
