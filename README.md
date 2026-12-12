# Sistema de Análise de País — v6.7

Método de avaliação da **robustez estrutural** de um país: 9 blocos, vetos, fit share e classificação. Inclui um motor de cálculo em Python.

| Pasta | Conteúdo |
|---|---|
| `docs/` | Documento do método v6.7 (`.md`, `.pdf`, `.html`) |
| `config/v6.7.yaml` | Todas as regras numéricas da v6.7 (pesos, thresholds, perfis, vetos, janelas) |
| `config/v7-rascunho.yaml` | Proposta v7: herda a v6.7 e liga as decisões estruturais (dois scores, teto por bloco crítico, novos vetos e indicadores, Monte Carlo) |
| `motor/` | Motor de cálculo |
| `dados/exemplaria.yaml` | Modelo de ficheiro de entrada (país **fictício**, valores ilustrativos) |
| `pipeline/` | Pipeline de dados automático (APIs do Banco Mundial e do FMI) |
| `dados/eventos.yaml` | Eventos de veto declarados pelo analista, por país e ano |
| `resultados/` | Resultados do pipeline: ranking, resumo CSV e relatório de cada país |
| `tests/` | 51 testes (motor, pipeline, correções da auditoria, países âncora sintéticos) |
| `relatorios/` | Relatórios gerados (`.md`, `.json`, `.html`) |

## Uso

Requer Python 3.10+ e `pyyaml`; `pandoc` é opcional (para HTML).

```bash
python -m motor analisar dados/exemplaria.yaml --html
python -m motor analisar dados/exemplaria.yaml --config config/v7-rascunho.yaml --html
python -m motor validar config/v6.7.yaml
python -m pytest -q
```

Para analisar um país real: copie `dados/exemplaria.yaml`, substitua valores, anos e fontes, e declare o tipo de cada valor (observado, projecao, triangulado, substituicao, excluido, nao_aplicavel). O motor calcula sozinho os derivados por método (juros reais, reservas em meses, Basic Balance) a partir das entradas.

Para mudar o método, edite a configuração e suba `versao`. O motor não tem thresholds no código. Para testar uma decisão da v7 isoladamente, crie um ficheiro com `herda: v6.7.yaml` e só essa alteração.

## Pipeline de dados automático

Descarrega ~45 indicadores das APIs públicas do Banco Mundial (WDI e WGI) e do FMI (WEO e Fiscal Monitor) para todos os países, de 2000 até hoje, monta o ficheiro de entrada de cada país e corre o motor.

```bash
python -m pipeline baixar                       # descarrega as séries para cache/ (cerca de 15 min da primeira vez)
python -m pipeline correr --ano 2025            # todos os países
python -m pipeline correr --ano 2025 --paises BRA PRT MEX
```

O mapa entre os indicadores do método e as séries das APIs está em `pipeline/fontes.yaml`. Os resultados ficam em `resultados/<ano>/` (`ranking.md`, `resumo.csv` e `paises/<ISO3>.md`).

Limites atuais:
- Cerca de um terço do peso do método ainda não é automático (Freedom House, RSF, ITUC, SIGI, GRI, PEFA, HHI, EMP, entre outros): conta como Excluído e baixa o fit share.
- Conflito armado e default têm de ser declarados em `dados/eventos.yaml`. Sem eles, a classificação final fica indeterminada; o ranking mostra a **classe provisória** (após os vetos macro).
- Perfis (P1–P3), acesso a mercado e dívida em moeda estrangeira são atribuídos automaticamente e devem ser revistos.
