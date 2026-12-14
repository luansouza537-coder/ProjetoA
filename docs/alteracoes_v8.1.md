# Alterações da v8.1 — liberdade de imprensa pelo V-Dem

## Por quê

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
- Mudam de classe três países que estavam no limite: Indonésia (74,9 → 75,1) e Bulgária (74,9 → 75,0)
  sobem para Forte; El Salvador (55,2 → 54,5) desce para Frágil.
- Backtest 2005–2021: AUC para default ou crise cambial igual (0,72); default soberano 0,77 em 2005–2014
  (0,78 na v8.0) e 0,73 em 2015–2021 (igual). A mudança não piora a previsão; o ganho é ter um dado atual.

## Revisão geral (14 de dezembro de 2026)

Revisão de dados e de código depois da v8.1. Nenhuma correção muda nota ou classe de 2025.

- **Nota mostrada contra a classe.** A classe usa a nota exata; o site mostrava a nota arredondada. Um país com
  54,6 aparecia com “55” e classe Intermediário (Moderado começa em 55). Agora o arredondamento nunca chega a um
  limite de classe que a nota não atinge: mostra “54,6” (Bielorrússia, Guiné 39,5, El Salvador 54,5). O mesmo vale
  para `resumo.csv` e `historico.csv` (`pipeline.arredondar_nota`): na v8.0 a Bulgária tinha 74,96 e ficava
  gravada como 75,0 Moderado.
- **Valor imputado com empate.** Quando vários países dadores têm o mesmo score (escala saturada), o valor
  mostrado era o de um dador qualquer — 8 países apareciam com pobreza “estimada” de 85,3%, o valor da RD Congo.
  Agora é a mediana dos empatados (o score não muda).
- **Fonte repetida.** Indicadores com várias colunas do mesmo gráfico mostravam a fonte três vezes.
- **Validação.** A liberdade de imprensa entra nos limites, nas quebras de série e no cruzamento com a Freedom
  House; as 3 anomalias novas (Nicarágua, Síria, Eslovênia) foram verificadas e são reais.
- **Página “O que mudou”.** Mudança de classe com variação de nota abaixo de 0,1 deixa de aparecer como “−0,0”.
- Português do Brasil nas expressões que faltavam (governança, ensino fundamental, pesquisa e desenvolvimento,
  “testamos”, “na época”, “por quê”, “a revisar”).

Verificado e sem erro: reprodução exata dos 217 países a partir do cache; 0 links internos quebrados em 267
páginas; arquivos para baixar iguais aos resultados; textos que o site procura nas saídas do motor ainda batem
depois da conversão para PT-BR; valores extremos (Nauru, Sudão do Sul, Suriname, El Salvador) conferem com as fontes.

## Decisões pendentes resolvidas (dez. 2026)

- **Atrasos a credores oficiais ou em moeda local (17 países “por decidir”).** Seguimos a convenção das agências
  de rating: atrasos só a credores oficiais ou em moeda local não são calote soberano. Os 17 (AFG, ATG, CAF, COD,
  DJI, GAB, GMB, GRD, HTI, IRQ, KHM, MRT, NIC, PAK, STP, SYR, TZA) ficam declarados como `default: nenhum` em
  `dados/eventos.yaml`, com a justificação mostrada na ficha do país. Nenhuma classe muda (já não tinham veto).
  Para GAB, GRD e TZA a nota diz também que o Banco Mundial registra atrasos a credores privados que a base do
  método (Bank of Canada / Bank of England) não classifica como calote.
- **Os 4 defaults herdados de 2024 (“por confirmar”).** Conferidos com os atrasos de 2025 do Banco Mundial
  (International Debt Statistics), aplicando o mesmo limite do método (0,5% do PIB a credores privados):
  - Rep. do Congo (~2,0% do PIB) e Serra Leoa (~2,2%, atrasos antigos a credores comerciais): **confirmados**.
  - Dominica (atrasos quitados) e Moçambique (~0,08%): **resolvidos**. Dominica passa de Frágil para
    Intermediário; Moçambique de Crítico para Frágil.
- **Nome da classe.** “Intermédio” (português de Portugal) passa a **“Intermediário”** em todo o projeto,
  incluindo os resultados guardados e os backtests. Os limites de nota não mudam.
