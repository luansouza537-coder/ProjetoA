# Sistema de Análise de País — v6.7

Método de avaliação da **robustez estrutural** de um país: 9 blocos, vetos, fit share e classificação. Inclui um motor de cálculo em Python.

| Pasta | Conteúdo |
|---|---|
| `docs/` | Documento do método v6.7 (`.md`, `.pdf`, `.html`) |
| `config/v6.7.yaml` | Todas as regras numéricas da v6.7 (pesos, thresholds, perfis, vetos, janelas) |
| `config/v7-rascunho.yaml` | Proposta v7: herda a v6.7 e liga as decisões estruturais (dois scores, teto por bloco crítico, novos vetos e indicadores, Monte Carlo) |
| `motor/` | Motor de cálculo |
| `dados/exemplaria.yaml` | Modelo de ficheiro de entrada (país **fictício**, valores ilustrativos) |
| `tests/` | 43 testes (regras, correções da auditoria, países âncora sintéticos) |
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
