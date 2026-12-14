# Alterações da v8.1 — liberdade de imprensa pelo V-Dem

## Porquê

A liberdade de imprensa vinha da pontuação da RSF (Repórteres Sem Fronteiras) publicada pelo Our World in Data, mas
essa série para em 2021. Com a janela periódica de 6 anos, 177 países ainda usavam o valor de 2021, e os territórios
pequenos recebiam valores estimados a partir dele.

## O que muda

- **Novo indicador `imprensa`** (área H, peso 10, o mesmo da RSF): média de três medidas do V-Dem, avaliadas por
  especialistas e atualizadas todo ano: censura do governo aos meios de comunicação, assédio a jornalistas e
  autocensura. A média (cerca de −3 a +3) passa para 0–100 com `50 + 15 × média` (100 = mais livre).
  Fonte: V-Dem via Our World in Data, gráfico `key-media-freedoms`.
- **Fonte de recurso.** Onde o V-Dem não cobre o país (Andorra, Belize, Brunei, Liechtenstein, Palestina, Tonga,
  Samoa), usa-se a pontuação RSF convertida para a mesma escala: `95,9 − 1,066 × RSF`, regressão nos 1.529 pares
  país-ano de 2013–2021 com os dois dados (correlação −0,86).
- **Limiares** verde 80 e vermelho 43, escolhidos para manter a proporção de países em cada faixa que a RSF tinha
  em 2021 (14% verde, 25% vermelho). Nos anos com os dois dados, a faixa coincide em 79% dos casos.
- **Equivalente**, como a RSF na v8.0: mede o mesmo conceito, por isso não reduz a cobertura dos dados.
- Janela periódica (6 anos), para a fonte de recurso de 2021 continuar a contar.

## Efeito (2025)

- Cobertura: nenhum país perde dados; 177 valores a mais vêm de dado real em vez de estimativa
  (V-Dem 2025 cobre 173 países do universo, mais 7 pela fonte de recurso).
- Nota média −0,14 pontos; maior mudança: Ilhas Marianas do Norte, −2,8.
- Mudam de classe três países que estavam no limite: Indonésia (74,9 → 75,1) e Bulgária (75,0 → 75,0,
  arredondamento) sobem para Forte; El Salvador (55,2 → 54,5) desce para Frágil.
- Backtest 2005–2021: AUC para default ou crise cambial igual (0,72); default soberano 0,77 em 2005–2014
  (0,78 na v8.0) e 0,73 em 2015–2021 (igual). A mudança não piora a previsão; o ganho é ter um dado atual.
