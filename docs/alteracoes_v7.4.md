# Alterações da v7.4 (face à v7.3)

**Motivo.** Segundo sinal de risco bancário. O alerta da v7.2 (credit gap > 10 p.p.) precisa de uma série longa de
crédito para estimar a tendência e falha em muitos países. A configuração está em `config/v7.4.yaml` (herda a v7.3).
A nota e as classes não mudam.

## Alerta «crédito a subir depressa»

- **Regra:** crédito ao setor privado (% do PIB, Banco Mundial `FS.AST.PRVT.GD.ZS`) mais de 20 p.p. acima do valor
  de há 5 anos. Categoria `alerta`: aparece em «A acompanhar» e não conta para a escada de vetos.
- **Motor:** o veto genérico por indicador aceita `variacao_5a: true` (usa valor − valor de há 5 anos).
- **Calibração (2005–2014, sem contar países já em crise bancária, 1 398 países-ano):**

  | Subida em 5 anos | Países-ano | Crise bancária nos 3 anos seguintes | Sem o sinal |
  |---|---|---|---|
  | > 10 p.p. | 362 | 10,5% | 1,7% |
  | > 15 p.p. | 225 | 14,2% | 2,0% |
  | **> 20 p.p.** | **139** | **18,0%** | **2,5%** |
  | > 25 p.p. | 90 | 23,3% | 2,7% |

  Com 20 p.p., 55 desses países-ano não tinham o alerta do credit gap; nesses, a taxa de crise foi 12,7% (3× a base).
- **Backtest completo (v7.4):** 262 países-ano com o alerta, crise bancária em 18,0% contra 3,6%. AUC da nota igual.
- **Em 2025:** China, Timor-Leste e Burundi.

## Site (sem efeito no método)

- Resumo das fichas montado por regras conforme o caso: razão da classe quando não segue a nota, comparação com a
  média da região, área mais forte e mais fraca com a nota, e a variação desde há 5 anos com a área que mais mexeu.
  Quando o ano de partida cai em 2020 ou 2021 (pandemia), compara com 2019.
- Gráficos pequenos da evolução de cada área (`resultados/historico.csv` passa a guardar a nota das nove áreas).
