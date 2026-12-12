# Alterações da v6.9 (face à v6.8)

**Motivo.** Em 2025, as monarquias do Golfo ocupavam o topo do ranking v6.8: Omã 90, EAU 89, Qatar 89 e Arábia
Saudita 87, todas acima da Dinamarca. Havia três causas:

- **A democracia pesava muito pouco.** Era 1 das 5 linhas do bloco F2, que vale 7% do total.
- **Os dados em falta eram os que mais prejudicariam estes países.** Faltavam democracia, imprensa, religião,
  direitos laborais e género. Como os dados em falta saem do denominador, a ausência ajudava-os.
- **As escalas de percentis saturavam cedo.** Bastava o percentil 60 do WGI para ter nota 100.

Faltava também medir a dependência do petróleo. A configuração está em `config/v6.9.yaml` (herda a v6.8).

## As regras

1. **Novo bloco H — «Liberdades e direitos» (peso 12, era 5).** Junta democracia liberal (V-Dem), direitos
   políticos e liberdades civis (Freedom House), liberdade de expressão (V-Dem), voz e responsabilização (WGI),
   liberdade de imprensa (RSF), poder político das mulheres (V-Dem) e o GRI de religião, que continua sem fonte. Os
   7 pontos de peso que H ganha saem de A (10 → 9), C (15 → 13), D (18 → 16) e E (18 → 16).
2. **F2 passa a «Governação e Estado de direito».** Fica com as dimensões WGI de estabilidade política, qualidade
   regulatória e controlo da corrupção (60%) e com o Estado de direito (40%). Voz e responsabilização, democracia e
   imprensa passam para o bloco H.
3. **Dois tetos de classe** (`teto_instituicoes` aceita agora uma lista de regras). Com cobertura suficiente:
   - H abaixo de 25 → no máximo Moderado (regimes sem eleições livres nem imprensa livre);
   - F2 abaixo de 15 → no máximo Moderado. O limiar desce de 25 para 15 porque a escala ficou mais exigente
     (regra 5); 15 corresponde, como antes, a governação abaixo do percentil ~38.
4. **Imputação prudente** (`imputacao`). Quando falta um dado recente de democracia, liberdades, desigualdade,
   pobreza, NEET, emprego precário ou participação feminina, usa-se o valor do dador no **percentil 25 do score**.
   - Os dadores são os países da mesma região e grupo de rendimento (pelo menos 3). Se não houver 3, usam-se os
     países do mesmo grupo de rendimento.
   - O valor imputado entra como Triangulado: perde metade do peso no fit share e acrescenta incerteza.
   - O site marca estes valores como «estimado».
5. **Percentis mais exigentes.** Nas dimensões WGI, a nota 100 só chega no percentil 85, contra 60 antes. A nota 0
   fica no percentil 30.
6. **Dependência do petróleo medida.** O indicador «Combustíveis em % das exportações de bens» (Banco Mundial
   TX.VAL.FUEL.ZS.UN) entra no bloco D no lugar do HHI, que não tinha fonte. Até 20% vale 100 e a partir de 60%
   vale 0.
7. **Género no bloco E.** O SIGI passa a vir acompanhado da participação feminina no trabalho em % da masculina
   (OIT, SL.TLF.CACT.FM.ZS).

## Fontes novas

Todas são públicas e gratuitas. As séries de democracia e liberdades vêm do Our World in Data (`fonte: owid` em
`pipeline/fontes.yaml`):

| Indicador | Fonte |
|---|---|
| Democracia liberal | V-Dem |
| Liberdade de expressão | V-Dem |
| Poder político das mulheres | V-Dem |
| Direitos políticos e liberdades civis | Freedom House |
| Liberdade de imprensa | RSF |
| Tipo de regime (só informativo, mostrado no site) | Regimes of the World |

A série da RSF no OWID termina em 2021. Por isso tem janela «periódico» e conta como substituição, porque usa a
pontuação em vez da posição.

## Efeito no ranking de 2025

- **Distribuição:** Forte 35, Moderado 72, Intermédio 40, Frágil 28, Crítico 18. Ficam 24 países sem nota, contra
  40 na v6.8, porque a imputação completa a cobertura mínima de microestados e de países que não publicam dados.
- **Saem de Forte (16):**
  - Omã (90 → 73), EAU (89 → 73), Qatar (89 → 74), Arábia Saudita (87 → 71) e Kuwait (79 → 63);
  - Vietname, Brunei, Malásia, Indonésia, Macau;
  - Paraguai, Panamá, Mongólia, Micronésia, Samoa, Tonga.
- **Entram em Forte:**
  - democracias ricas que a escala saturada deixava empatadas: Islândia, Áustria, Finlândia, Polónia, Uruguai,
    França, Japão, Nova Zelândia, Chile, Antígua e Barbuda;
  - países que passam a ter dados suficientes: Andorra, Seicheles, Aruba e Palau.
- **Descem uma classe** autocracias de rendimento médio, entre elas Uzbequistão, Argélia, Líbia, Bielorrússia,
  Jordânia, Laos e Bangladesh.

## Backtest 2005–2021 (`resultados/backtest/v6.9/`)

| | v6.8 | v6.9 |
|---|---|---|
| AUC default soberano | 0,74 | 0,73 |
| AUC crise cambial | 0,69 | 0,71 |
| AUC default ou cambial | 0,69 | **0,72** |
| Default ou cambial em 3 anos — classe Forte | 1,2% | **0,6%** |
| Default ou cambial em 3 anos — classe Crítico | 40,0% | 42,3% |
| AUC crise bancária (2005–2014) | 0,33 | 0,25 |

A separação entre classes melhora nas crises de dívida e de moeda. Nas crises bancárias piora. Essas crises
concentram-se nas democracias ricas em 2007–2008, que a v6.9 valoriza mais, e o score nunca as antecipou. É para
isso que serve o veto de boom de crédito da v7.1-rascunho.

## Limites conhecidos

- **A imputação é prudente dentro do grupo, não em termos absolutos.** O pior quartil dos países ricos continua a
  ter pobreza extrema perto de zero. Por isso o Gini e a pobreza imputados ao Golfo ainda dão nota alta. A
  penalização no fit share e a marca «estimado» são o aviso.
- **O teto H < 25 apanha também autocracias eleitorais e democracias em erosão.** Exemplos: Índia, Singapura,
  Tailândia. Para quase todos não faz diferença, porque a nota já está abaixo de Forte.
- **Sem fonte automática:** liberdade religiosa (GRI), direitos laborais (ITUC) e SIGI.
