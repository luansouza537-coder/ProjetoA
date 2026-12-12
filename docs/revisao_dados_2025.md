# Revisão de dados — avaliação 2025 (v7.1)

Revisão feita em dezembro de 2026, país a país, sobre os dados que alimentam a avaliação padrão.
Este documento lista os problemas, explica a causa e propõe como os evitar. As correções foram aplicadas
depois — ver a secção 8.

Verificações automáticas usadas:

1. Intervalos plausíveis por indicador (185 sinalizações, a maior parte legítimas).
2. Quebras de série: um salto anómalo de um ano para o outro desde 2017.
3. Cruzamento de fontes (WGI × CPI, V-Dem × Freedom House).
4. Coerência dos perfis (P1–P4) com o regime cambial.
5. Detalhe de cada veto, para confirmar a sua origem.
6. Leitura linha a linha dos conflitos UCDP de 2025.

## 1. Erros confirmados nas fontes (o dado está errado)

| País | Indicador | O que aparece | Realidade provável | Efeito |
|---|---|---|---|---|
| Kuwait | Crédito privado (% PIB) | 92% em 2019 → 6% em 2020 → 4,9% em 2025 | ~80–90% (quebra de série do Banco Mundial) | Nota 0 em crédito; B penalizado sem razão |
| Bielorrússia | NEET jovens | 65,7% em 2024 (anos anteriores 5–7%) | ~6% | E muito penalizado |
| Filipinas | NEET jovens | Salto em 2023 | Mudança de inquérito | Menor |
| Fiji | Assinaturas móveis | 574 por 100 hab. | ~110 | Nenhum (o indicador tem teto) |

## 2. Projeções tratadas como observações

O Banco Mundial preenche os anos recentes com as projeções da ONU (WPP 2024) e com estimativas modeladas da OIT.
O pipeline marca estes valores como «observado».

- **Saldo migratório.**
  - Ucrânia: +1,7 milhões em 2025, um valor impossível em guerra.
  - Cuba: só −22 mil por ano, apesar do êxodo de 2022–2024 (mais de 1 milhão de pessoas).
- **População, fecundidade e esperança de vida de 2024–25.** São também do WPP. Para a Ucrânia, a Síria e o Sudão podem estar muito longe da realidade.
- **Desemprego modelado da OIT.** Catar 0,13%, Camboja 0,26%, Níger 0,39%. São números do modelo e não medem um mercado de trabalho com informalidade.

## 3. Erros de regras e de classificação (erros do projeto)

1. **Perfis de uniões monetárias.**
   - Estes países não têm política monetária própria, mas não estavam em nenhuma lista e caíam no P4 (padrão) por omissão. Deviam estar no P2 (união monetária ou economia dolarizada), como os países do euro.
     - UEMOA: BEN, BFA, CIV, GNB, MLI, NER, SEN, TGO.
     - CEMAC: CMR, CAF, TCD, COG, GNQ, GAB.
     - ECCU: ATG, DMA, GRD, KNA, LCA, VCT.
     - Usam o euro: AND, MCO, SMR.
   - **Efeito:** eram avaliados pelo câmbio real, juros reais, pressão sobre a moeda e reservas próprias, como se controlassem a sua moeda.
   - *Nota: a primeira versão deste relatório dizia o contrário (que estavam no P2 e deviam ir para o P4). Era um erro de leitura do ficheiro de perfis, detetado ao aplicar a correção.*
2. **P1 incompleto.**
   - O critério do P1 é câmbio flutuante, dívida sobretudo em moeda local e rating ≥ AA−.
   - A Chéquia (AA−) cumpre-o e faltava.
   - Israel (A) e Islândia (A+) não cumprem o rating mínimo, por isso ficam como estão; a primeira versão sugeria-os por engano.
   - A China está no P1 porque o método inclui o yuan entre as moedas de reserva; é uma decisão de método, não um erro.
3. **Conflitos atribuídos ao país errado.**
   - O motor lê todos os países do campo `location` de um conflito interestatal UCDP.
   - A linha «United Kingdom, United States of America, Yemen (North Yemen)» (ataques aos Houthis) faz aparecer «conflito de baixa intensidade no país» nas páginas dos EUA e do Reino Unido. O combate é no Iémen.
   - O mesmo pode acontecer a qualquer país que intervenha no estrangeiro.
4. **Dívida maioritariamente em moeda estrangeira.**
   - A marca `divida_predominante_fx` nunca está ativa para nenhum país, porque nenhum processo a preenche.
   - Por isso o grupo de limiares «fx» da dívida pública (25/50% do PIB) nunca é usado.
   - Países como Argentina, Líbano, Zâmbia ou Laos, com dívida sobretudo em dólares, são avaliados com limiares mais brandos.
   - **Não foi corrigido automaticamente.** A aproximação possível com dados gratuitos (dívida pública externa do Banco Mundial ÷ dívida pública do FMI) marcava 65 países. Entre eles estavam a Colômbia e a Turquia, cuja dívida em moeda local está nas mãos de estrangeiros, e o Jibuti, com 198%. O teste mostrou que esta aproximação cria tantos erros como resolve. Fica como decisão de método (ver secção 8).
5. **Vetos de dívida na UEMOA.**
   - Benim (59% do PIB), Costa do Marfim, Togo e Senegal disparam o veto com o limiar «fronteira» de 55%.
   - A união monetária tem o seu próprio critério de convergência (70%). O veto está tecnicamente certo segundo a regra, mas a regra não distingue o caso.

## 4. Estados de incumprimento desatualizados

A avaliação de 2025 usa a base BoC–BoE de 2025, que descreve o estado de **2024**, e a regra «o incumprimento continua até haver dados novos».

**Provavelmente já resolvidos** (reestruturação concluída em 2024–2025), mas que continuam a contar como default:

- **Gana**: troca de eurobonds em outubro de 2024.
- **Zâmbia**: acordo com obrigacionistas em 2024.
- **Sri Lanka**: troca de obrigações em dezembro de 2024.
- **Ucrânia**: reestruturação dos eurobonds em agosto de 2024; os GDP warrants foram trocados em 2025.
- **Suriname**: concluída em 2023; continuam atrasados residuais.

**A verificar:**

- Etiópia: ainda em default em 2025, provavelmente correto.
- Dominica: 1,1% do PIB a credores privados; parece um resíduo histórico.
- Serra Leoa, Rep. do Congo, Moçambique.
- Itens marcados «A REVER»: Síria, Haiti, RD Congo, Paquistão.

A base BoC–BoE regista atrasos com credores que não aderiram à reestruturação (holdouts). Por isso um país pode «estar em default» na base, apesar de ter normalizado a relação com o mercado.

## 5. Distorções de método (o dado está certo, mas mede outra coisa)

1. **Serviço da dívida.**
   - Cai quando o país deixa de pagar: Gana, Etiópia e Líbano parecem saudáveis.
   - Sobe com recompras antecipadas: El Salvador, 79%, dispara o veto.
   - Inclui dívida entre empresas do mesmo grupo: Cazaquistão, 64%, por causa das petrolíferas.
2. **Gini da Índia (0,23).** É calculado sobre o consumo, não sobre o rendimento, e não é comparável com os outros países.
3. **Juros reais.** Usam a taxa ativa dos bancos em vez da taxa de política monetária: Brasil 37,5%, Madagáscar 47,6%.
4. **Dependência energética acima de 100%** em centros de refinação e reexportação: Malta 387%, Singapura 294%.
5. **Reservas em meses de importações.**
   - Guiana: as importações do setor petrolífero inflacionam o denominador, o que dispara o veto.
   - Ilhas Caimão: território com paridade fixa ao dólar, para o qual o veto não faz sentido.
6. **V-Dem vs Freedom House.** O V-Dem é sistematicamente mais severo: Guiana, Índia, México, Mongólia, Roménia e Eslovénia diferem mais de 35 pontos. Não é um erro, mas o peso dado a cada fonte muda a nota.
7. **Números oficiais duvidosos.**
   - Venezuela: homicídios 41 → 12,6 e subnutrição 15,6% → 5,3%.
   - Níger: inflação de −4,7% em 2025 (FMI WEO).
8. **Mudanças de metodologia.** Internet no Paquistão (17% → 57%) e matrícula em Andorra.
9. **Nota P3 não implementada.** A nota para usar o RNB em vez do PIB na Irlanda não está aplicada; hoje não tem efeito prático.

A verificação cruzada de corrupção (WGI × CPI) passou: nenhuma diferença acima de 30 percentis.

## 6. Porque é que havia informação errada

1. **Confiança total nas fontes oficiais.** O pipeline descarrega e usa os dados sem verificar se são plausíveis. O Banco Mundial e o FMI também têm erros e quebras de série, e nada os apanhava.
2. **Mistura de estimativas e observações.** As APIs não distinguem uma projeção da ONU de um censo. O projeto herdou essa ambiguidade.
3. **Atribuições feitas à mão e nunca revistas.** As listas de perfis foram escritas uma vez e não foram confrontadas com uma fonte externa (por exemplo, a classificação AREAER do FMI).
4. **Interpretação simplificada de fontes complexas.** No UCDP, «lugar do conflito» não é o mesmo que «país envolvido».
5. **Desfasamento temporal dos eventos.** Uma base anual descreve o ano anterior. Arrastar esse estado sem revisão manual deixa passar reestruturações já concluídas.
6. **Substituições que mudam o significado.** Quando falta o indicador ideal, usa-se um parecido (taxa ativa em vez de taxa de política monetária, consumo em vez de rendimento) sem assinalar a diferença.
7. **Os testes verificam o código, não os dados.** Os 81 testes garantem que o motor calcula bem, mas não que os números de entrada fazem sentido.

## 7. Como evitar

1. **Comando `python -m pipeline validar`, a correr no CI antes de publicar.**
   - Intervalos plausíveis por indicador (por exemplo, NEET 0–60%, telemóveis até 250 por 100 habitantes).
   - Deteção de quebras de série: variação anual acima de 4 desvios-padrão da série do país.
   - Cruzamento de fontes (WGI × CPI, V-Dem × Freedom House, saldo migratório × ACNUR).
   - O CI falha se aparecer uma anomalia nova que não esteja numa lista de exceções revista.
2. **Ficheiro `dados/correcoes.yaml`.**
   - Substitui ou anula valores concretos (país, indicador, ano), com o motivo e a fonte.
   - Exemplo: o crédito do Kuwait passa a vir do banco central e o NEET da Bielorrússia de 2024 é anulado.
   - Cada correção aparece no site como «corrigido manualmente».
3. **Tipo «projeção».** Os valores do WPP e os da OIT modelados passam a ser marcados como estimativa, com o selo «Estimado» no site. Para países em guerra ou com crises migratórias, ficam sem peso.
4. **Perfis derivados de uma lista de uniões monetárias.** UEMOA, CEMAC, ECCU e os países que usam o euro ou o dólar ficam no P2, e um teste falha se algum deles sair do P2.
5. **Revisão anual de defaults.**
   - Uma fila «a confirmar» com cada default herdado do ano anterior.
   - O site mostra «estado de 2024 — por confirmar» até alguém validar.
6. **UCDP corrigido.** Num conflito interestatal, o conflito só conta para o país onde se combate, usando o campo de localização geográfica do evento (base GED). Ser parte no conflito passa a ser um alerta separado: «envolvido em conflito no estrangeiro».
7. **Marca de dívida em moeda estrangeira preenchida automaticamente,** a partir da série de composição da dívida (BM/FMI) ou de uma lista revista.
8. **Revisão humana regular.** Este relatório pode ser gerado automaticamente todos os anos e revisto antes de cada publicação.

## 8. Correções aplicadas (dezembro de 2026)

**Ferramentas novas**
- `python -m pipeline validar --ano AAAA` aplica as regras de `pipeline/validacao.yaml` e escreve o resultado em `resultados/<ano>/validacao.md`. A atualização mensal corre-o antes de gerar o site e para se houver anomalias por rever.
  - **Limites plausíveis:** apanham valores impossíveis.
  - **Quebras de série:** valor que se afasta muito da mediana dos 5 anos anteriores.
  - **Cruzamento de fontes:** corrupção (WGI × CPI), democracia (V-Dem × Freedom House), voz e responsabilização (WGI × Freedom House).
  - **Defaults por confirmar:** só aviso, não faz falhar.
- `dados/correcoes.yaml` guarda 18 correções: 8 anulações de erros da fonte e 10 avisos sobre dados oficiais duvidosos. Aplicam-se a todas as versões e anos, e cada uma aparece na página do país em «Notas sobre os dados».
- `dados/validacao_revista.yaml` guarda as 70 anomalias revistas e consideradas reais ou plausíveis, cada uma com a explicação. Exemplos: a adesão da Croácia ao euro, o petróleo da Guiana, a queda do regime sírio.

**Dados**
- **Anulados:**
  - crédito privado e credit gap do Kuwait de 2020 em diante;
  - NEET da Bielorrússia em 2024 e das Filipinas em 2023;
  - telemóveis das Fiji em 2023–2024;
  - exportações de combustíveis do Barém em 2021–2024 (≈0% num exportador de petróleo) e do Laos em 2023;
  - saldo migratório da Ucrânia em 2024–2025 e de Cuba em 2022–2025.
- **Projeções da ONU:** esperança de vida, fecundidade, população idosa e saldo migratório de 2024 em diante passam a ser Projeção.
- **Dependência de cereais:** nos exportadores líquidos passa a usar importações ÷ (produção + importações). A fórmula antiga dava 22% à Ucrânia em 2024, quando o valor real é cerca de 1%.

**Perfis e eventos**
- **P2:** entram as uniões monetárias (UEMOA, CEMAC, ECCU) e os territórios que usam o euro, o dólar, o franco suíço, o dólar australiano, a libra ou a coroa dinamarquesa. Entra também Curaçau/São Martinho.
- **P1:** entra a Chéquia.
- **Conflitos:**
  - Quando um dos lados de um conflito interestatal é uma coligação de governos, esses governos ficam com «conflito no estrangeiro» (só informativo), em vez de conflito no país.
  - EUA e Reino Unido deixam de ter «conflito no país».
  - Israel, Irão, Rússia e Ucrânia mantêm-se, porque se combateu nos seus territórios.
- **Defaults de 2025 revistos à mão** em `dados/eventos.yaml`:
  - **Já resolvidos:** Gana, Zâmbia, Sri Lanka e Suriname.
  - **Confirmados como ainda em incumprimento:** Ucrânia, Etiópia, Líbano, Venezuela, Bielorrússia, Rússia, Sudão, Zimbabué, Cuba e Maláui.
  - **Por confirmar** (o site assinala-o): Rep. do Congo, Dominica, Moçambique e Serra Leoa.

**Efeito no ranking de 2025 (v7.1)**
- **Mudam de classe:**

  | País | Antes | Depois | Porquê |
  |---|---|---|---|
  | Gana | Intermédio | Moderado | default resolvido |
  | Sri Lanka | Intermédio | Moderado | default resolvido |
  | Zâmbia | Frágil | Intermédio | default resolvido |
  | Suriname | Crítico | Intermédio | default resolvido |
  | Bielorrússia | Frágil | Intermédio | NEET corrigido; nota passa de 54,9 para 55,6, o default mantém-se |
  | Dominica | Intermédio | Frágil | perfil P2; nota passa de 55,3 para 54,8 |
  | Liechtenstein | sem nota | Forte | perfil P2: a área de preços e moeda passa a ter cobertura suficiente |

- **Distribuição:** Forte 34, Moderado 76, Intermédio 38, Frágil 23, Crítico 17; 29 sem nota.
- **Backtest 2005–2021:** praticamente igual (AUC 0,75 para default e 0,72 para default ou crise cambial).

**Fica por decidir (decisões de método, não erros de dados)**
- **Dívida em moeda estrangeira:** é preciso escolher uma fonte fiável da composição da dívida por moeda, ou declarar os casos à mão.
- **Vetos de dívida na UEMOA:** usar o limiar de 70% do PIB da união?
- **Serviço da dívida baixo em países em incumprimento:** neutralizar o indicador enquanto o default estiver ativo?
- **Juros reais:** a taxa ativa dos bancos continua a ser usada como substituto da taxa de política monetária.
- **Desemprego modelado da OIT:** fica como está; a informalidade já compensa parte do problema.
