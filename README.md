# Sistema de Análise de País — v8.1

Método de avaliação da **robustez estrutural** de um país: 9 blocos, vetos, fit share e classificação. Inclui um motor de cálculo em Python.

| Pasta | Conteúdo |
|---|---|
| `docs/auditoria_3_paises.md` | Auditoria de Brasil, Noruega e Malaui (dez. 2026): o que está certo, o que foi corrigido e as hipóteses para a v9 |
| `docs/teste_futuro.md` | Congelamento da v8.1 e regras do teste com anos novos (2022 em diante), escritas antes de ver os resultados |
| `docs/` | Documento original do método v6.7 (`.md`, `.pdf`, `.html`), alterações de cada versão (`alteracoes_v*.md`) e datas e resumos das versões (`versoes.yaml`). O site gera ainda um documento técnico da versão em uso a partir da configuração (`site/metodo/tecnico.html`, `pipeline/documento.py`) |
| `config/v8.1.yaml` | Versão oficial: v8.0 com a liberdade de imprensa pelo V-Dem (atualizado todo ano) em vez da série RSF parada em 2021; RSF só como recurso onde o V-Dem não cobre (ver `docs/alteracoes_v8.1.md`) |
| `config/v8.0.yaml` | v7.9 + substitutos classificados (equivalentes sem penalização; o SPI sai da nota) e pesos testados (ver `docs/alteracoes_v8.0.md`) |
| `config/v7.9.yaml` | v7.8 + emprego informal (OIT), refugiados (ACNUR) e igualdade de mulheres e homens na lei (Banco Mundial) na nota; 4 dados de contexto (ver `docs/alteracoes_v7.9.md`) |
| `config/v7.8.yaml` | v7.7 com as escalas da governança revistas (percentil 50 do mundo → 50 em 100; teto da governança em 35; ver `docs/alteracoes_v7.8.md`) |
| `config/v7.7.yaml` | v7.6 + vacinação, médicos, conclusão do primário e cozinha limpa na nota; 4 dados de contexto (ver `docs/alteracoes_v7.7.md`) |
| `config/v7.6.yaml` | v7.5 + qualidade das estatísticas (SPI) na nota, juros do Banco Mundial como recurso e 16 dados de contexto (ver `docs/alteracoes_v7.6.md`) |
| `config/v7.5.yaml` | v7.4 + países com poucos dados sem vantagem (áreas com pouca cobertura puxadas para 50, sem Forte abaixo de 65% de dados; ver `docs/alteracoes_v7.5.md`) |
| `config/v7.4.yaml` | v7.3 + alerta de crédito a subir depressa (> 20 p.p. do PIB em 5 anos; ver `docs/alteracoes_v7.4.md`) |
| `config/v7.3.yaml` | v7.2 + taxa de suicídio (janela periódica) e pobreza multidimensional (PNUD/OPHI) com dados (ver `docs/alteracoes_v7.3.md`) |
| `config/v7.2.yaml` | v7.1 + dívida em moeda estrangeira detectada, limiar de dívida de 70% na UEMOA e CEMAC, serviço da dívida com nota mínima em default e alerta de risco bancário (ver `docs/alteracoes_v7.2.md`) |
| `config/v7.1.yaml` | v7.0 + anos esperados de escolaridade, subnutrição, SPAR da OMS, Índice de Percepção da Corrupção e dependência de cereais (ver `docs/alteracoes_v7.1.md`) |
| `config/v7.0.yaml` | v6.9 + pressão cambial (EMP), dívida das famílias e de curto prazo, proteção social, IDH-D, expectativa de vida, direitos laborais (OIT) e homicídios (ver `docs/alteracoes_v7.0.md`) |
| `config/v6.9.yaml` | v6.8 + bloco “Liberdades e direitos”, dois tetos, imputação prudente, percentis mais exigentes e dependência do petróleo (ver `docs/alteracoes_v6.9.md`) |
| `config/v6.8.yaml` | v6.7 + teto institucional, crédito em U e informalidade (ver `docs/alteracoes_v6.8.md`) |
| `config/v6.7.yaml` | Todas as regras numéricas da v6.7 (pesos, thresholds, perfis, vetos, janelas) |
| `config/v7.1-rascunho.yaml` | v7 corrigida pelo backtest (F2 no score, G como sinal de longo prazo, veto de boom de crédito) |
| `config/v7-rascunho.yaml` | Proposta v7: herda a v6.7 e liga as decisões estruturais (dois scores, teto por bloco crítico, novos vetos e indicadores, Monte Carlo) |
| `motor/` | Motor de cálculo |
| `dados/exemplaria.yaml` | Modelo de arquivo de entrada (país **fictício**, valores ilustrativos) |
| `pipeline/` | Pipeline de dados automático (APIs do Banco Mundial, do FMI e da OIT; V-Dem, Freedom House e RSF via Our World in Data) |
| `dados/eventos.yaml` | Correções manuais aos eventos de veto, por país e ano (sobrepõem-se à base automática) |
| `dados/eventos_auto.yaml` | Base de eventos gerada (`python -m pipeline eventos`) |
| `resultados/crises.csv` | Inícios de crise 2000+ (default, bancária, cambial), alvo do backtest |
| `resultados/` | Resultados do pipeline: ranking, resumo CSV e relatório de cada país |
| `dados/correcoes.yaml` | Correções manuais aos dados das fontes (anular, substituir ou assinalar), com o motivo |
| `dados/validacao_revista.yaml` | Anomalias da validação automática já revistas à mão |
| `pipeline/validacao.yaml` | Regras da validação automática (limites, quebras de série, cruzamento de fontes) |
| `tests/` | 140 testes (motor, pipeline, resumo das fichas, alerta de crédito, correções da auditoria e da revisão de dados, mudança de ano, páginas “O que mudou”, margem, CSV, países âncora sintéticos) |
| `relatorios/` | Relatórios gerados (`.md`, `.json`, `.html`) |

## Instalação

Precisa do Python 3.10 ou mais recente.

```bash
git clone https://github.com/luansouza537-coder/ProjetoA.git
cd ProjetoA
pip install -r requirements.txt
```

## Uso

Requer Python 3.10+ e `pyyaml`; `pandoc` é opcional (para HTML).

```bash
python -m motor analisar dados/exemplaria.yaml --html
python -m motor analisar dados/exemplaria.yaml --config config/v7-rascunho.yaml --html
python -m motor validar config/v6.7.yaml
python -m pytest -q
```

Para analisar um país real: copie `dados/exemplaria.yaml`, substitua valores, anos e fontes, e declare o tipo de cada valor (observado, projecao, triangulado, substituicao, excluido, nao_aplicavel). O motor calcula sozinho os derivados por método (juros reais, reservas em meses, Basic Balance) a partir das entradas.

Para mudar o método, edite a configuração e suba `versao`; acrescente a versão a `docs/versoes.yaml` e escreva `docs/alteracoes_vX.md`. O motor não tem thresholds no código. Para testar uma decisão da v7 isoladamente, crie um arquivo com `herda: v6.7.yaml` e só essa alteração.

## Pipeline de dados automático

Baixa ~45 indicadores das APIs públicas do Banco Mundial (WDI e WGI) e do FMI (WEO e Fiscal Monitor) para todos os países, de 2000 até hoje, monta o arquivo de entrada de cada país e corre o motor.

```bash
python -m pipeline baixar                       # baixa as séries paro cache/ (cerca de 15 min da primeira vez)
python -m pipeline eventos                      # base de eventos: defaults, conflitos, crises
python -m pipeline correr --ano 2025            # todos os países
python -m pipeline backtest                     # 2005–2021: o score antecipa as crises?
python -m pipeline cobertura --ano 2025         # que países e indicadores têm dados
python -m pipeline validar --ano 2025           # dados impossíveis, quebras de série, fontes contraditórias
python -m pipeline site                         # gera o site estático em site/
python -m pipeline correr --ano 2025 --paises BRA PRT MEX
```

O mapa entre os indicadores do método e as séries das APIs está em `pipeline/fontes.yaml`. Os resultados ficam em `resultados/<ano>/` (`ranking.md`, `resumo.csv` e `paises/<ISO3>.md`).

Limites atuais:
- Cerca de 11% do peso do método ainda não é automático (SIGI, GRI, PEFA, DSA, emigração de qualificados, salários, entre outros): conta como Excluído e baixa o fit share.
- Todas as versões compartilham `pipeline/fontes.yaml`; cada configuração lista em `ignorar_dados` os dados que ainda não usava, para os resultados antigos se manterem reprodutíveis. Na v6.9, democracia, liberdades, desigualdade, pobreza e emprego faltando são imputados de forma prudente (pior quartil dos países parecidos, tipo Triangulado).
- Controle territorial e capacidade do Estado (funcional / não funcional) não são automáticos: declare-os em `dados/eventos.yaml`.
- Perfis (P1–P3) e acesso a mercado vêm de listas em `pipeline/fontes.yaml` (revistas em dezembro de 2026; um teste garante que as uniões monetárias estão no P2). A dívida predominantemente em moeda estrangeira ainda não é detectada automaticamente: declare-a em `dados/eventos.yaml`.
- Antes de publicar, `python -m pipeline validar` tem de passar (a atualização para se não passar). Erros comprovados das fontes vão para `dados/correcoes.yaml`; valores estranhos mas reais vão para `dados/validacao_revista.yaml`. Ver `docs/revisao_dados_2025.md`.

## Reprodução e revisão externa

```bash
python -m pipeline verificar --ano 2025         # refaz o cálculo com o cache e compara com resultados/2025/resumo.csv
python -m pipeline pacote --ano 2025            # relatorios/reproducao-v<versão>-2025-<data>.zip
```

O pacote junta os dados brutos tal como foram baixados (`cache/`, que não vai para o git), o código, a
configuração, as correções, a base de eventos e os resultados publicados, com um manifesto SHA-256 e um `LEIA-ME.md`
para quem revê. Quem o recebe corre `python -m pipeline verificar --ano 2025 --cache cache --hoje <ano dos dados>`
e deve obter “Reprodução exata”. A atualização guarda o pacote como artefacto da execução no GitHub Actions
(90 dias).

## Manutenção anual

- **Fila de revisão.** A página interna `revisao.html` do site (não indexada; https://projeto-a-gules.vercel.app/revisao.html) lista os defaults e conflitos por confirmar do ano publicado e do ano seguinte, com a fonte a verificar e um modelo para copiar para `dados/eventos.yaml`.
- **Aviso automático.** Se a validação encontrar anomalias novas, a atualização para e abre uma issue no GitHub com o relatório (ou comenta a issue que já estiver aberta).
- **“O que mudou”.** Quando `correr` produz resultados diferentes dos publicados, guarda os anteriores em `resultados/<ano>/resumo_anterior.csv` (com a data e a versão do método em `resumo_anterior.yaml`); a página `mudou.html` compara-os e compara também o ano anterior em `resultados/historico.csv`.
- **Risco de crise bancária.** `pipeline/risco_bancario.py` calcula um índice à parte (fora da nota), com cinco sinais de crédito, porque a nota não antecipa crises bancárias. O backtest relata a sua AUC e as taxas de crise por nível; o site mostra-o nas fichas (ver `docs/alteracoes_v7.6.md`).
- **Outros dados.** A seção `outros` de `pipeline/fontes.yaml` lista dados de contexto do Banco Mundial, do FMI e da OIT mostrados nas fichas e nos CSV, sem entrar na nota; acrescentar um é uma linha.
- **Margem e descargas.** As fichas mostram a margem provável da nota (Monte Carlo com 500 simulações sobre os valores estimados; os dados faltantes não entram) e o site publica CSV em `site/dados/`.
- **Edições novas das bases de eventos.** A base de defaults (BoC–BoE, edição 2025, cobre 2024) e a de conflitos (UCDP/PRIO 26.1, cobre 2025) saem uma vez por ano. Quando sair a edição nova, atualizar `URL_BOC`, o nome da folha e `URL_UCDP` em `pipeline/eventos.py`. A validação avisa em “Fontes desatualizadas” quando a última edição tem mais de um ano de atraso.
- **Anos sem edição nova.** Repete-se o último estado conhecido, e as declarações de `dados/eventos.yaml` continuam válidas (“declaração de AAAA, mantida até haver dados novos”). A validação lista-os em “Eventos por confirmar”.
- **Anos-limite.** Os dados baixam-se até ao ano atual e os valores do FMI desse ano em diante contam como Projeção: os limites acompanham a data (`carregar_fontes` em `pipeline/__main__.py`).

## Base de eventos

`python -m pipeline eventos` gera `dados/eventos_auto.yaml` (eventos por país e ano, lidos pelo `correr`) e `resultados/crises.csv`.

| Evento | Fonte | Regra |
|---|---|---|
| Default soberano (veto existencial) | BoC–BoE Sovereign Default Database 2025 (até 2024) | Atrasados ao FMI, ou calote a credores privados externos ≥ 0,5% do PIB. Calote só oficial ou em moeda local ≥ 1% do PIB fica com nota “A REVER”, sem veto. Anos após 2024 usam o estado de 2024. |
| Conflito armado | UCDP/PRIO Armed Conflict v26.1 (até 2025) | Intensidade 2 (≥ 1000 mortes/ano) = guerra; intensidade 1 = baixa intensidade (alerta). Conflitos extrassistêmicos excluídos. Nos conflitos entre Estados contam todos os países listados como local. |
| Crise bancária | Laeven & Valencia (2018), tabela do anexo | Anos de início 2000–2017 (`dados/fontes_eventos/`). Depois de 2017 não há dados. |
| Crise cambial | Banco Mundial PA.NUS.FCRF (calculada) | Depreciação face ao USD ≥ 30% e ≥ 10 p.p. acima da do ano anterior. |

**Quando as fontes discordam sobre um calote (regra de dez. 2026).** A base que define o calote é a BoC–BoE. As outras fontes (Banco Mundial International Debt Statistics, FMI, agências de rating) só servem para atualizar, nos anos que a BoC–BoE ainda não cobre, os casos que ela já registra: confirmar que continuam, ou registrar que terminaram (atrasos a credores privados abaixo de 0,5% do PIB). Não criam calotes novos: um país que só aparece com atrasos noutra fonte recebe uma nota informativa na ficha, sem alerta (por isso a Serra Leoa, registrada pela BoC–BoE, está em default, e a Tanzânia, que só aparece no Banco Mundial, não). Única exceção: um calote público e inequívoco de títulos (agência de rating em “SD” ou “RD”) pode ser declarado antes da edição seguinte da BoC–BoE, com a fonte na nota.

Num default, conta como novo episódio em `crises.csv` a entrada em default, um novo calote de obrigações em moeda estrangeira ou uma subida ≥ 2 p.p. do PIB do calote privado, com pelo menos 3 anos entre episódios. O primeiro ano da série (2000) não conta.

## Backtest

`python -m pipeline backtest [--de 2005 --ate 2021 --horizonte 3 --config ...]` calcula o score de cada país em cada ano
só com dados até esse ano e verifica se começa uma crise nova nos 3 anos seguintes. Resultados em
`resultados/backtest/v<versão>/` e conclusões em `docs/backtest_conclusoes.md`.

Resumo (v8.1, versão oficial e congelada): AUC 0,75 para default, 0,71 para crise cambial e 0,72 para default ou crise
cambial (0,69 na v6.8; da v7.0 à v8.0 varia entre 0,71 e 0,72); 0,8% dos país-anos Fortes tiveram default ou crise
cambial nos 3 anos seguintes, contra 35% dos Críticos. Nos mesmos país-anos, o PIB per capita sozinho dá 0,59 para
default ou crise cambial (`pipeline.backtest.comparar_com_renda`). A nota não antecipa crises bancárias (15,3% dos
Fortes tiveram uma). O
alerta de risco bancário da v7.2 (credit gap > 10 p.p.) não muda a classe, mas quando está ligado houve crise bancária
nos 3 anos seguintes em 18,8% dos casos, contra 3,2% sem ele; o índice de risco bancário à parte da nota
(`pipeline/risco_bancario.py`) tem AUC de 0,78 para crises bancárias.

Resumo (v6.7): AUC 0,75 para default e 0,69 para crise cambial; taxa de default ou crise cambial em 3 anos de
2,9% nos Fortes contra 40% nos Críticos. O score não antecipa crises bancárias; o veto de boom de crédito da
v7.1-rascunho (credit gap > 10 p.p.) sim: 20% de crises bancárias em 3 anos quando acionado, contra 4%.

Comparar versões:

```bash
python -m pipeline backtest --config config/v6.7.yaml
python -m pipeline backtest --config config/v7.1-rascunho.yaml
```

## Site (Vercel) — “Raio-X dos Países”

`python -m pipeline site` gera em `site/` um site estático para o público em geral:

- **Início:** o que é o projeto, as 9 áreas, como ler a nota, mapa-múndi, destaques e perguntas frequentes.
- **Ficha de cada país:** resumo em linguagem simples, as áreas em cartões com os números principais explicados,
  evolução da nota desde 2005, comparação com a região e o grupo de renda, e os detalhes técnicos num botão.
- **Explorar** (ordenar por nota geral ou por área, filtros) e **Comparar** (até 3 países lado a lado).
- **Como funciona** e **O método é confiável?** (o backtest em linguagem simples).

O comando também recalcula `resultados/historico.csv` (nota de cada país em cada ano; usa o cache de dados).
Os textos e nomes simples dos indicadores estão em `pipeline/site.py`; o estilo e o JavaScript em
`pipeline/site_estatico/`. O mapa vem de `dados/mapa_mundo.json` (Natural Earth, gerado por `pipeline/mapa.py`).

Publicar na Vercel (uma vez): entrar em vercel.com com a conta do GitHub → **Add New… → Project** → escolher este
repositório → **Deploy**. O `vercel.json` já diz à Vercel para servir a pasta `site/` sem build. A partir daí,
cada push para `main` atualiza o site.

Atualização manual: `.github/workflows/atualizar.yml` só roda quando alguém clica em **Run workflow**
na aba Actions (não há agendamento). Pede o ano do ranking (padrão 2025), baixa os dados, recalcula o ranking desse ano e o backtest, gera o site e grava
no repositório.
