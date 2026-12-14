# Alterações da v7.2 (face à v7.1)

**Motivo.** Resolver quatro problemas de método identificados na revisão de dados de dezembro de 2026
(`docs/revisao_dados_2025.md`, seção 8). A configuração está em `config/v7.2.yaml` (herda a v7.1). Não há dados
novos na nota; há uma série auxiliar nova (dívida pública externa, Banco Mundial IDS `DT.DOD.DPPG.CD`).

## 1. Dívida predominantemente em moeda estrangeira

A regra existia desde a v6.7, mas nunca era aplicada: nenhum país estava marcado. Agora:

- **Critério:** a dívida pública externa (IDS) representa ≥ 60% da dívida pública total (FMI), com dado até 3 anos.
  - Nos países de renda baixa e média, a dívida externa do Estado é quase toda em moeda estrangeira.
  - O limiar de 60% deixa de fora os países em que estrangeiros detêm dívida em moeda local: Colômbia (56%), Peru (49%), Indonésia (45%).
- **Efeito:** a dívida pública passa a ser avaliada com os limiares “fx”, 25% do PIB (verde) e 50% (vermelho), tanto na nota como no veto.
- **Não se aplica** ao P1 (moeda de reserva) nem ao P2 (sem moeda própria).
- **Ajustes manuais** em `pipeline/fontes.yaml` (`divida_fx`):
  - Argentina incluída (não tem dados no IDS).
  - Cazaquistão excluído: a dívida externa é das empresas públicas.
  - Turcomenistão excluído: dados incoerentes.
  - Uma declaração em `dados/eventos.yaml` tem sempre prioridade.
- **Em 2025:** 33 países marcados, entre eles Argentina, Geórgia, Laos, Líbano, Mongólia, Paraguai, Sérvia e Ucrânia.

## 2. Limiar de dívida nas uniões monetárias africanas

UEMOA e CEMAC usam o critério de convergência das próprias uniões: 70% do PIB (vermelho), 50% (verde). Antes era
o limiar “fronteira” (55%), que acionava o veto de dívida no Benin, na Costa do Marfim e no Togo.

## 3. Serviço da dívida em default

Um país em default paga pouco porque deixou de pagar (Gana, Etiópia e Líbano pareciam saudáveis). Enquanto o
default estiver ativo, o serviço da dívida fica com a nota mínima (`pior_com_default`).

*Opção rejeitada:* tornar o indicador Não aplicável. Fazia subir a nota de quem tinha serviço da dívida alto e
estava em default, como Moçambique.

## 4. Alerta de risco bancário

- **Regra:** crédito privado mais de 10 p.p. do PIB acima da tendência (credit gap). É o limiar do BIS para ativar a reserva contracíclica dos bancos.
- **É só um alerta:** não muda a classe e aparece no site em “A acompanhar”.
- **Por quê:** a nota não antecipa crises bancárias (AUC 0,24), porque as crises de 2008 foram em países ricos e bem classificados. O alerta cobre essa lacuna.
- **Motor:** os vetos genéricos (`indicador` + `limiar`) passam a ler a entrada do país quando o indicador não está na nota. O credit gap saiu da nota na v7.0.

## Efeito no ranking de 2025

| País | v7.1 | v7.2 | Por quê |
|---|---|---|---|
| Benin | Frágil (40,4) | Intermediário (42,1) | limiar da UEMOA: sai o veto de dívida |
| Costa do Marfim | Frágil (49,5) | Intermediário (51,6) | limiar da UEMOA: sai o veto de dívida |
| Rep. Centro-Africana | Frágil (38,6) | Intermediário (40,2) | limiar da CEMAC |
| Bielorrússia | Intermediário (55,6) | Frágil (52,5) | serviço da dívida com nota mínima em default |

- Notas mais baixas sem mudar de classe: Mongólia, Macedônia do Norte e Sérvia (dívida em moeda estrangeira), Líbano.
- **Distribuição:** Forte 34, Moderado 76, Intermediário 40, Frágil 21, Crítico 17; 29 sem nota.
- **Alerta de risco bancário em 2025:** só Timor-Leste (credit gap de 15,5 p.p.).

## Backtest 2005–2021 (`resultados/backtest/v7.2/`)

- **AUC:** igual à v7.1. Default 0,75, crise cambial 0,72, default ou cambial 0,72.
- **Alerta de risco bancário:** ligado em 264 país-anos. Houve crise bancária nos 3 anos seguintes em **18,8%** deles, contra 3,2% nos restantes (5,9 vezes mais).
- **Interpretação:** é o primeiro sinal do método que antecipa crises bancárias.

## Fica de fora

- **Juros reais com a taxa do banco central:** não há uma fonte gratuita e acessível. Continua sendo usada a taxa ativa dos bancos, como Substituição.
- **Composição exata da dívida por moeda:** a regra usa a dívida externa como aproximação. Os casos duvidosos são corrigidos em `pipeline/fontes.yaml` ou `dados/eventos.yaml`.
