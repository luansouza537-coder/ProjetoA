# Alterações da v7.0 (face à v6.9)

**Motivo.** Acrescentar dados que faltavam ao retrato do país, usando só fontes públicas que se podem baixar
automaticamente. A configuração está em `config/v7.0.yaml` (herda a v6.9).

Não confundir com as propostas `v7-rascunho` e `v7.1-rascunho` (dois scores, novos vetos): essas continuam sendo
rascunhos.

## Dados novos

| Indicador | Bloco | Fonte | Escala (0 → 100) |
|---|---|---|---|
| **EMP — pressão cambial** | B | Banco Mundial, calculada (câmbio PA.NUS.FCRF e reservas FI.RES.TOTL.CD) | 2 → 1 desvio-padrão |
| **Dívida das famílias** (% PIB) | B, com o crédito privado | FMI Global Debt Database (HH_LS) | 100 → 60 |
| **Dívida externa de curto prazo** (% das reservas) | D | Banco Mundial DT.DOD.DSTC.IR.ZS | 100 → 30 |
| **Proteção social** (% da população coberta) | C | OIT, ODS 1.3.1, via Our World in Data — substituição | 30 → 80 |
| **IDH ajustado à desigualdade** | E | PNUD via Our World in Data | 0,5 → 0,7 |
| **Expectativa de vida** | E (saúde) | Banco Mundial SP.DYN.LE00.IN | 65 → 80 anos |
| **Direitos laborais** (cumprimento, 0 a 10) | E | OIT, ODS 8.8.2, via Our World in Data — substitui o ITUC | 5 → 1 |
| **Homicídios** (por 100 mil habitantes) | F1 | UNODC via Banco Mundial VC.IHR.PSRC.P5 | 15 → 2 |

### Como se calcula a EMP

Usa a versão anual de Eichengreen, Rose e Wyplosz, sem a componente dos juros:

- EMP = variação % do câmbio − *w* × variação % das reservas, com *w* = dp(câmbio) / dp(reservas).
- O resultado é expresso em desvios-padrão face aos 10 a 20 anos anteriores do próprio país, sem usar informação
  futura.
- Acima de 2 desvios-padrão liga o alerta grave “EMP > 2 dp”, que já existia no método mas estava sempre por
  verificar. Continua a não se aplicar aos perfis P1 e P2.
- Validação em episódios conhecidos: Sri Lanka 2022 = 10,6, Argentina 2023 = 4,2, Nigéria 2024 = 5,2.

## Pesos que mudam

- **B:** o crédito privado passa a ser a linha “Endividamento privado”, com o mesmo peso de 15: crédito 60% e dívida
  das famílias 40%.
- **D:** a dependência de cereais (sem fonte) passa de 8 para 2. Os 6 pontos vão para a dívida de curto prazo.
- **E, saúde:** mortalidade infantil 35, despesa do próprio bolso 25, expectativa de vida 40.
- **F1:** a execução do investimento (sem fonte) passa de 20 para 10. Os 10 pontos vão para os homicídios, com
  janela de 5 anos porque os dados do UNODC saem com atraso.

## Reprodutibilidade das versões anteriores

Todas as versões compartilham o mesmo `pipeline/fontes.yaml`. Por isso cada configuração tem agora uma lista
`ignorar_dados`: dados automáticos que essa versão ainda não usava.

| Versões | `ignorar_dados` |
|---|---|
| v6.7, v6.8 e rascunhos v7 | democracia, rsf, emp, proteção social, IDH-D, ituc |
| v6.9 | emp, proteção social, IDH-D, ituc |
| v7.0 | lista vazia |

Verificação: com esta regra, a v6.7, a v6.8 e a v6.9 dão exatamente os mesmos resultados de antes.

## Efeito no ranking de 2025

- **Distribuição:** Forte 36, Moderado 73, Intermediário 41, Frágil 26, Crítico 18.
- **9 países mudam de classe:**
  - entram em Forte a Letônia e o Luxemburgo; Antígua e Barbuda sai;
  - Uzbequistão e Quirguistão: Intermediário → Moderado;
  - Tunísia e Madagascar: Frágil → Intermediário;
  - Kosovo: Moderado → Intermediário;
  - as Bermudas passam a ter nota.
- **Mais dados:** o fit share mediano dos classificados sobe de 77% para 80% (máximo 86%). O peso do método sem
  fonte automática desce para 12%.

## Backtest 2005–2021 (`resultados/backtest/v7.0/`)

| | v6.9 | v7.0 |
|---|---|---|
| AUC default soberano | 0,73 | 0,74 |
| AUC crise cambial | 0,71 | 0,71 |
| AUC default ou cambial | 0,72 | 0,72 |
| Default ou cambial em 3 anos — classe Forte | 0,6% | 0,7% |
| Default ou cambial em 3 anos — classe Crítico | 42,3% | 40,0% |

O alerta de pressão cambial é informativo. Quando dispara, 7,5% dos país-anos têm default nos 3 anos seguintes,
contra 3,8% quando não dispara; para crises cambiais, 8,1% contra 4,5%.

## O que continua sem fonte automática

- **Bloqueados:**
  - risco de dívida do FMI (DSA): a lista do FMI recusa downloads automáticos;
  - liberdade religiosa (GRI), dependência de cereais e emigração de qualificados: não estão no Our World in Data;
  - PEFA e execução do investimento: o site do PEFA não está autorizado na rede.
- **Sem série pública utilizável:** SIGI, SPAR, salários, inflação núcleo e expectativas, regras fiscais, pensões e
  EGDI.

Qualquer destes pode entrar como arquivo manual em `dados/`.

## Correções de dezembro de 2026 (caso de Cuba)

Cuba aparecia em 4.º lugar a contar do fim, com 29, ao lado do Sudão e do Sudão do Sul. A nota usava só 47% dos
dados e nenhum dos blocos macroeconômicos centrais: B tinha 0% de cobertura, C 11% e D 16%. Tinha dois erros em
sentidos opostos.

1. **Default com o último PIB conhecido** (`pipeline/eventos.py`, até 5 anos de idade).
   - O calote só era avaliado com o PIB do próprio ano ou do anterior. Cuba (PIB até 2020) ficava sem o
     veto, apesar de 14,5 bilhões de USD em atraso, dos quais 3 bilhões a bancos estrangeiros
     (2,8% do PIB).
   - A Eritreia tem PIB só até 2011, fora do limite de 5 anos. É declarado à mão em `dados/eventos.yaml`
     (≈ 18% do PIB a credores privados).
   - A Síria passa a “A REVER” (17,7% do PIB em atraso a credores oficiais).
2. **Sem bloco macro, não há nota** (`cobertura_minima.pelo_menos_um_macro: [B, C, D]`, só na v7.0). Além de
   5 blocos com dados, é preciso que B, C ou D tenha pelo menos 50% de cobertura.
   - Ficam sem nota 6 países que a tinham: Cuba, Bermudas, Palau, Territórios palestinianos, Somália e
     Turcomenistão.
   - Cuba só tinha passado a ter nota na v6.9, por causa dos valores estimados.
3. **A página dos países sem nota mostra os alertas graves** e explica quando o que falta são os dados
   econômicos.

Depois das correções:

- **Ranking 2025:** 188 países com nota. Forte 35, Moderado 72, Intermediário 39, Frágil 24, Crítico 18.
- **Notas mais baixas:** Iêmen, Sudão, Sudão do Sul, Moçambique e Afeganistão.
- **Backtest v7.0:** AUC 0,75 para default, 0,72 para crise cambial e 0,72 para default ou cambial. Os
  backtests das outras versões foram recalculados com a base de eventos corrigida; as conclusões não mudam.
