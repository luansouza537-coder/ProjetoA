# Alterações da v7.8 (face à v7.7)

**Problema.** Os indicadores de governança do Banco Mundial (WGI: eficácia do governo, estabilidade política,
qualidade da regulação, controle da corrupção, Estado de direito, voz e responsabilização) são **percentis**: dizem
em que posição o país está entre todos os países do mundo, e metade fica sempre abaixo de 50. Desde a v6.9 a escala
era 30 → 0 e 85 → 100. Com ela, um país exatamente no meio da tabela tinha 36 em 100 e um terço dos países ficava com
zero. O Brasil, entre os percentis 31 e 41, tinha **9 em 100** em “Governança e justiça” — a nota de um país em
colapso institucional, quando está no meio da tabela mundial.

**Correção.** Configuração: `config/v7.8.yaml`.

| Indicador | v6.9 – v7.7 | v7.8 |
|---|---|---|
| Percentis WGI (F1, F2, H) | 30 → 0, 85 → 100 | 10 → 0, 90 → 100 (percentil 50 → 50) |
| Índice de Percepção da Corrupção (0–100, desde a v7.1) | 30 → 0, 70 → 100 | 15 → 0, 75 → 100 |
| Teto da governança (F2) | abaixo de 15 → no máximo Moderado | abaixo de 35 → no máximo Moderado |
| Teto das liberdades (H) | abaixo de 25 → no máximo Moderado | sem mudança |

O teto da governança sobe para manter o mesmo significado da v6.9: governança entre os ~40% piores do mundo não
chega a Forte. A proteção que a escala dura queria dar — países ricos sem liberdades não chegarem a Forte — continua
garantida pelo teto das liberdades.

## Efeito em 2025

- Nota média +0,8 pontos (de −0,9 na Groenlândia e Guam a +2,6 na Tanzânia e Kosovo). A mediana de “Governança e
  justiça” passa de 34,5 para 48,7.
- “Governança e justiça”: Brasil 9 → 32 (nota 67,7 → 69,7), Índia 25 → 40, México 5 → 17, China 27 → 44,
  Arábia Saudita 63 → 70.
- Mudam de classe: Indonésia e Bulgária (Moderado → Forte), El Salvador e Jordânia (Frágil → Intermediário),
  Kiribati (Intermediário → Moderado).

## Backtest 2005–2021

A capacidade de antecipar crises fica praticamente igual — a mudança corrige o significado da nota, não a ordem dos
países.

| | v7.7 | v7.8 |
|---|---|---|
| AUC default | 0,75 | 0,75 |
| AUC crise cambial | 0,71 | 0,71 |
| AUC default ou crise cambial | 0,72 | 0,71 |
| Default ou crise cambial em 3 anos: Fortes | 0,8% | 0,8% |
| Default ou crise cambial em 3 anos: Críticos | 35% | 35% |

A AUC de “Governança e justiça” sozinha fica em 0,71 / 0,75 / 0,74 (default / cambial / ambos). As versões
anteriores se reproduzem sem mudanças.
