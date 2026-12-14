# Alterações da v7.1 (face à v7.0)

**Motivo.** Preencher lacunas do método com fontes automáticas verificadas e evitar que a educação fique sem dados
em 2026. A configuração está em `config/v7.1.yaml` (herda a v7.0).

Não confundir com a proposta `v7.1-rascunho` (dois scores, novos vetos), que continua sendo rascunho.

## Dados novos

| Indicador | Bloco | Fonte | Escala (0 → 100) |
|---|---|---|---|
| **Anos esperados de escolaridade** | E (educação, 40%) | PNUD via Our World in Data | 10 → 15 anos |
| **Subnutrição** (% da população) | E (saúde e alimentação, 20%) | FAO via Banco Mundial SN.ITK.DEFC.ZS | 15% → 2,5% |
| **Preparação para emergências de saúde (SPAR)** | E (linha que já existia) | OMS, ODS 3.d.1, via Our World in Data | 60 → 80 |
| **Índice de Percepção da Corrupção** | F2 (metade do peso da corrupção) | Transparência Internacional via Our World in Data | 30 → 70 |
| **Dependência de importação de cereais** | D (linha que já existia, peso 8) | FAO via Our World in Data, calculada | 60% → 30% |

Notas sobre o cálculo:

- **SPAR:** média das capacidades do Regulamento Sanitário Internacional avaliadas no ano, com pelo menos 7. Duas
  capacidades deixaram de ser avaliadas em 2020.
- **Dependência de cereais:** importações / (produção + importações − exportações), a definição da FAO, limitada
  a 0–100%.

## Pesos que mudam

- **D:** dependência de cereais 2 → 8, balança comercial 7 → 4, remessas 8 → 5.
- **E, saúde:** mortalidade infantil 30, despesa do próprio bolso 20, expectativa de vida 30, subnutrição 20.
- **E, educação:** matrícula no superior 40, LAYS 20, anos esperados de escolaridade 40.
- **F2, governança:** estabilidade política 34, qualidade regulatória 33, corrupção 33. A corrupção se divide em
  WGI 17 e Índice de Percepção da Corrupção 16.

## Fica de fora

- **Pobreza multidimensional:** o Our World in Data só publica o índice MPI, não a porcentagem de pobres que o
  método pede.

## Pipeline

- `fonte: owid` aceita `colunas` (prefixos), para calcular a média de várias colunas, e `minimo_colunas`.
- A chave do cache das séries do Our World in Data inclui a coluna, porque o mesmo gráfico pode ter várias.
- Os pedidos ao Our World in Data levam um User-Agent genérico. O site passou a recusar o User-Agent por padrão
  do Python.
- `ignorar_dados`: a v7.0 ignora `spar` e `dep_cereais`, e a v6.x também. Verificado: a v7.0 dá exatamente os
  mesmos resultados de antes.

## Efeito no ranking de 2025

- **Distribuição:** 187 países com nota. Forte 33, Moderado 74, Intermediário 38, Frágil 24, Crítico 18.
- **Mudam de classe 3 países:**
  - **Japão** (Forte → Moderado, 76,7 → 74,9): importa 70% dos cereais. Fica a 0,1 pontos do corte.
  - **Luxemburgo** (Forte → Moderado, 75,1 → 71,9): a dependência de cereais chega a 100% por causa das
    reexportações, e o SPAR é de 69.
  - **Kosovo** (passa a sem nota): não tem dados de cereais na FAO. Com o peso maior desse indicador, a cobertura
    do bloco D desce de 55% para 48% e deixa de haver um bloco macro com dados suficientes.
- **Mais dados:** fit share mediano 82%, máximo 88%. O peso do método sem fonte automática desce para 11%.

## Backtest 2005–2021 (`resultados/backtest/v7.1/`)

| | v7.0 | v7.1 |
|---|---|---|
| AUC default soberano | 0,75 | 0,75 |
| AUC crise cambial | 0,72 | 0,71 |
| AUC default ou cambial | 0,72 | 0,72 |
| Default ou cambial em 3 anos — classe Forte | 0,7% | 0,8% |

A capacidade de antecipar crises fica praticamente igual. Os dados novos servem sobretudo o retrato do país:
educação, fome, saúde e corrupção.

## Limite conhecido

A dependência de cereais trata da mesma forma um país pobre que depende de importações e um país rico do mercado
único europeu (Luxemburgo) ou uma economia que paga as importações com facilidade (Japão). Uma revisão futura pode
ponderá-la pela renda ou pelas reservas.
