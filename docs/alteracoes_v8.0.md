# Alterações da v8.0 (face à v7.9)

**Motivo.** Uma revisão externa do método levantou três perguntas: os substitutos medem mesmo o mesmo que o
indicador que substituem? Os pesos das áreas têm justificação? E a nota do Brasil tem um «incumprimento» em 2006
que não aconteceu. A v8.0 responde às três, sempre com o backtest de 2005 a 2021 como árbitro. A configuração está
em `config/v8.0.yaml` (herda a v7.9).

## 1. Substitutos classificados

Cada substituto passa a ter uma de três categorias:

| Indicador do método | Substituto usado | Categoria | Efeito |
|---|---|---|---|
| Dívida externa (% do PIB) | Dívida externa em % do RNB | **Equivalente** (só muda o denominador) | Deixa de baixar a cobertura |
| Direitos laborais (ITUC) | Cumprimento dos direitos laborais (OIT, ODS 8.8.2) | **Equivalente** (mesmo conceito, outra fonte) | Deixa de baixar a cobertura |
| Liberdade de imprensa (posição RSF) | Pontuação RSF | **Equivalente** (mesmo índice) | Deixa de baixar a cobertura |
| Produção industrial | Crescimento do valor acrescentado da indústria | Aproximado | Mantém a penalização de 0,25 |
| Juros reais (taxa de política) | Taxa de empréstimo real | Aproximado | Mantém; retirá-lo piora o backtest |
| Despesa em proteção social | População coberta por prestações sociais | Aproximado | Mantém; retirá-lo piora o backtest |
| Informalidade (OIT) | Emprego vulnerável (onde a OIT não tem a taxa) | Aproximado | Mantém |
| Juros da dívida (FMI) | Juros do governo central (Banco Mundial) | Aproximado | Mantém |
| Avaliação PEFA das finanças públicas | Qualidade das estatísticas (SPI) | **Não comparável** | **Sai da nota**; passa a «outros dados» |

Backtest de cada exclusão (AUC; 0,5 é acaso):

| Teste | Default | Cambial | Qualquer |
|---|---|---|---|
| v7.9 | 0,7479 | 0,7118 | 0,7146 |
| Sem juros reais | 0,7473 | 0,7095 | 0,7132 |
| Sem proteção social | 0,7475 | 0,7111 | 0,7130 |
| **Sem SPI** | **0,7492** | **0,7124** | **0,7161** |
| Sem os três | 0,7484 | 0,7097 | 0,7132 |

Só a saída do SPI melhora os três alvos. A diferença é pequena mas, em «qualquer crise», o intervalo de confiança
(bootstrap emparelhado por país) não inclui zero: +0,0015 [+0,0001; +0,0029]. A linha «capacidade de
implementação» da Capacidade do Estado fica só com a eficácia do governo (WGI).

## 2. Atrasos mínimos ao FMI deixam de ser incumprimento

A base do Bank of Canada / Bank of England regista 48 milhões de dólares de atrasos do Brasil ao FMI em 2006
(0,004% do PIB, um atraso de calendário: o Brasil tinha pago antecipadamente toda a dívida ao FMI em 2005). A regra
tratava qualquer atraso ao FMI como incumprimento. Agora exige pelo menos **0,05% do PIB**. O caso seguinte mais
pequeno é o Iraque em 2000 (0,13%), por isso a mudança só afeta o Brasil em 2006, que deixa de ter o alerta e
deixa de contar como crise no backtest. É uma correção de dados: vale para todas as versões.

## 3. Pesos testados

Quatro esquemas alternativos, com o backtest e o ranking de 2025: pesos iguais, mais peso à economia, mais peso às
condições de vida e mais peso às instituições. Nenhum antecipa melhor os três tipos de crise ao mesmo tempo: mais peso
à economia é melhor para os incumprimentos (+0,019, claro) mas não para as crises de moeda; mais peso às condições
de vida é claramente pior; mais peso às instituições é pior para os incumprimentos (−0,026, claro); pesos iguais
ficam dentro da margem de erro. Os pesos do método mantêm-se. Os resultados ficam no site, na página «E se os pesos fossem outros?», recalculada a cada atualização
(`python -m pipeline backtest --pesos ESQUEMA`).

## Backtest

Com a correção do Brasil 2006 nas duas versões:

| | v7.9 | v8.0 |
|---|---|---|
| Default | 0,7525 | **0,7537** |
| Cambial | 0,7118 | **0,7124** |
| Default ou cambial | 0,7172 | **0,7186** |
| Fortes com crise em 3 anos | 4 em 503 | 4 em 504 |

## Efeito em 2025

Nota média −0,1. Mudam de classe três países, todos à beira de um limite: a Bulgária (75,6 → 75,0) e a Indonésia
(75,4 → 74,9) passam de Forte a Moderado, e a Bielorrússia (55,8 → 54,6) de Intermédio a Frágil (tem um alerta grave).
A cobertura média dos dados sobe de 70% para 71%, porque os substitutos equivalentes deixam de contar como dado menos
fiável.

## Acrescentos que não mudam a nota

- **Rumo nos últimos 10 anos.** Etiqueta em cada ficha e filtro em «Explorar»: a melhorar depressa (≥ +8 pontos por
  década), a melhorar (≥ +3), estável, a piorar (≤ −3), a piorar depressa (≤ −8), pela regressão linear das notas dos
  últimos 10 anos (mínimo 8 anos). Se os dois últimos anos forem no sentido contrário com 5 pontos ou mais, junta
  «mas a recuperar» ou «mas a recuar» (por exemplo a Chéquia: 91 em 2015, 75 em 2023, 86 em 2025). Em 2025: 22 a
  melhorar depressa, 38 a melhorar, 50 estáveis, 40 a piorar, 37 a piorar depressa, 30 sem anos suficientes.
- **Dados de contexto novos:** produtividade do trabalho (PIB por trabalhador, OIT), resultados harmonizados dos
  alunos em testes internacionais e índice de capital humano (Banco Mundial).
- **Kit de reprodução:** `python -m pipeline verificar` e `python -m pipeline pacote` (ver o README). Verificado: o
  pacote, aberto numa pasta vazia, reproduz as 217 notas de 2025 com diferença máxima 0,000.

## Revisão a seguir à análise cruzada (mesma versão, a nota não muda)

- Israel: teste de funcionalidade do Estado declarado (5 critérios cumpridos), passa de «Moderado ou Intermédio»
  a Moderado.
- Página inicial: as notas mais baixas incluem os países com menos dados (Sudão, Iémen, Sudão do Sul), marcados com
  «*»; a tabela das classes diz quantos Críticos o são por alertas graves e não pela nota (15 de 17).
- Fichas: a frase das duas leituras assinala áreas abaixo de 40 que a média esconde; a margem passa a dizer que só
  mede o erro dos valores estimados, e um parágrafo novo dá a oscilação típica da nota de ano para ano (mediana de
  3,2 pontos entre países). Nos detalhes técnicos, «Incerteza» e «Limites extremos» explicam o que medem.
- «Como funciona»: uma justificação por área para o peso, assumindo que os pesos são uma escolha e não um resultado
  estatístico (sozinha, a área exterior, com 16%, antecipa pouco as crises; a governação, com 7%, é a que mais
  antecipa, e funciona como travão da classe).
- Validação e fila de revisão: os 17 atrasos a credores oficiais marcados «A REVER» em 2025 aparecem como «por
  decidir».
- Rodapé com a data do último cálculo; pergunta frequente sobre a diferença entre atualização mensal e dados anuais,
  e outra sobre o topo do ranking.
- Atualização mensal: limite de tempo de 90 para 240 minutos (19 backtests).
