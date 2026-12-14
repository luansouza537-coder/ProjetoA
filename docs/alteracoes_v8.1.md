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
- **Valor imputado com empate.** Quando vários países doadores têm o mesmo score (escala saturada), o valor
  mostrado era o de um doador qualquer — 8 países apareciam com pobreza “estimada” de 85,3%, o valor da RD Congo.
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

## Transparência (dez. 2026, sem mudar o cálculo)

Consenso de duas revisões críticas independentes: nenhum indicador novo e nenhuma mudança na nota; primeiro deixar
claro o que a nota é e testá-la em anos novos.

- **Versão congelada e teste com anos novos** (`docs/teste_futuro.md`, também no documento técnico, seção 6): o que
  fica congelado, as crises que contam, a janela, as métricas e o que conta como sucesso, escritos antes de ver os
  resultados. Etapa retrospectiva (notas de 2022–2024) e prospectiva (as notas de 2025 publicadas agora, contra as
  crises de 2026–2028).
- **A nota contra o PIB per capita** (página “O método é confiável?”): nos mesmos 2 714 país-anos, AUC 0,71 contra
  0,59 para default ou crise cambial; vantagem de +0,08 a +0,19 (IC 95% sorteando países inteiros).
  `pipeline.backtest.comparar_com_renda`.
- **Selo de versão** no rodapé de todas as páginas (método, ano avaliado, data do cálculo).
- **Histórico recolhido**: os relatórios das versões antigas ficam numa lista fechada; o documento da v6.7 aparece
  como histórico, não como documentação principal.
- **“O que mudou”** ganha a coluna “Tipo”: mudança nos dados do país, evento (guerra ou calote), revisão de dados ou do
  método, ou dados disponíveis.
- **Ficha do país**: quando metade dos dados é de um ano anterior ao avaliado, o cabeçalho diz; a explicação da classe
  lembra que é uma média do passado, não uma previsão para o país.

## Auditoria de três países e regra das fontes de calote (dez. 2026, sem mudar notas)

- **Auditoria de Brasil, Noruega e Malaui** (`docs/auditoria_3_paises.md`, publicada em `site/metodo/auditoria.html`):
  as três classes são defensáveis. Quatro hipóteses ficam para a v9 (demografia fora da nota, posição de investimento
  internacional no lugar do fundo soberano pendente, pior entre dado próprio antigo e estimativa, taxa do banco central).
- **Valor estimado com o dado próprio ao lado**: a nota de um valor estimado mostra o último dado do próprio país
  (por exemplo, a pobreza do Malaui: estimativa de 42%, último dado próprio de 75,4% em 2019).
- **Promessa corrigida**: o site deixa de dizer que estimar “não dá vantagem”; diz em quantos países o dado próprio
  antigo é pior do que a estimativa (27 em 2025), número calculado a cada atualização.
- **Regra quando as fontes discordam sobre um calote** (README, “Base de eventos”): a BoC–BoE define; as outras fontes
  só confirmam ou encerram casos que ela já registra.

## Revisão de bugs e incoerências (dez. 2026, sem mudar notas)

- **Validação não determinística.** Os percentis do cruzamento de fontes desempatavam países com o mesmo valor pela
  ordem de um set do Python, que muda a cada execução: a Eslovênia saía com percentil 95, 96 ou 97 na Freedom House.
  Num caso perto do limite, uma anomalia podia aparecer ou sumir ao acaso e parar a atualização. Agora os empates
  recebem o posto médio.
- **Nota arredondada para outra classe no texto.** O resumo da ficha dizia “Com nota 55” para um país com 54,6
  (Intermediário), e a página “O que mudou” e a frase do rumo podiam fazer o mesmo. Usam agora a mesma regra da nota em
  destaque.
- **Link com parâmetro inválido** (`explorar.html?ordem=XX`) deixava o Explorar vazio, com “ordenados por: undefined”.
  Valores que não existem no menu são ignorados.
- **Notas congeladas** da etapa prospectiva do teste guardadas numa cópia fixa (`resultados/congelado/v8.1-2025/`),
  protegida por um teste; antes só existiam no histórico do git e a próxima atualização as sobrescreveria.
- **README**: o resumo do backtest ainda chamava a v8.0 de versão oficial.
- Português do Brasil em textos que faltavam (“revisam”, “doadores”, “arquivos CSV para baixar”, “colocar lado a
  lado”) e avisos do pyflakes (f-strings sem variáveis, importações sem uso).
