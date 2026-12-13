"""Pacote de reprodução para revisão externa e verificação dos resultados publicados.

`pacote` junta num .zip tudo o que é preciso para refazer um ano: os dados brutos tal como foram descarregados
(cache/), o código, a configuração, as correções manuais, a base de eventos e os resultados publicados, com um
manifesto SHA-256 de cada ficheiro. Quem o recebe corre `python -m pipeline verificar --ano ANO --cache cache
--hoje ANO_DOS_DADOS` e confirma que obtém as mesmas notas, sem depender de as fontes terem mudado entretanto.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import io
import pathlib
import subprocess
import zipfile

import yaml

PASTAS = ["cache", "config", "motor", "pipeline", "tests", "docs"]
SOLTOS = ["README.md", "requirements.txt", "resultados/crises.csv", "resultados/historico.csv"]
TOLERANCIA = 0.05


def _git(raiz: pathlib.Path, *args) -> str:
    try:
        r = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, timeout=30)
        return r.stdout.decode().strip() if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def ficheiros(raiz: pathlib.Path, ano: int, versao: str) -> list[pathlib.Path]:
    fs = []
    for p in PASTAS:
        fs += [f for f in sorted((raiz / p).rglob("*")) if f.is_file() and "__pycache__" not in f.parts
               and f.suffix != ".pyc"]
    fs += [f for f in sorted((raiz / "dados").rglob("*")) if f.is_file() and "auto" not in f.relative_to(raiz).parts[:2]]
    extra = SOLTOS + [f"resultados/{ano}/resumo.csv", f"resultados/{ano}/ranking.md",
                              f"resultados/{ano}/validacao.md", f"resultados/backtest/v{versao}/backtest.md"]
    fs += [raiz / e for e in extra if (raiz / e).is_file()]
    fs += sorted((raiz / "resultados" / str(ano) / "paises").glob("*.md"))
    return fs


def leia_me(ano: int, versao: str, hoje: int, commit: str) -> str:
    return f"""# Pacote de reprodução — Sistema de Análise de País v{versao}, ano {ano}

Criado em {dt.date.today().isoformat()}{f" a partir do commit {commit}" if commit else ""}.

Este pacote contém os dados brutos exatamente como foram descarregados (pasta `cache/`), o código, a configuração
do método (`config/v{versao}.yaml`), as correções manuais (`dados/correcoes.yaml`), a base de eventos e os
resultados publicados (`resultados/`). `MANIFESTO.sha256` tem a impressão digital de cada ficheiro.

## Refazer o cálculo

Precisa de Python 3.10 ou mais recente.

```
pip install -r requirements.txt
python -m pytest -q
python -m pipeline verificar --ano {ano} --cache cache --hoje {hoje}
```

O último comando recalcula a nota e a classe de todos os países com os dados da pasta `cache/` e compara com
`resultados/{ano}/resumo.csv`. Termina com «Reprodução exata» se tudo coincidir (diferença de nota abaixo de
{str(TOLERANCIA).replace(".", ",")} pontos). `--hoje {hoje}` fixa o ano em que os dados foram descarregados, que
decide que valores do FMI contam como projeção.

Para refazer também o teste histórico (cerca de 5 minutos):

```
python -m pipeline backtest --config config/v{versao}.yaml
```

e comparar `resultados/backtest/v{versao}/backtest.md` com a versão do pacote.

## Onde está cada coisa

| O quê | Onde |
|---|---|
| Regras do método (pesos, escalas, alertas, limites) | `config/v{versao}.yaml` (herda das versões anteriores) |
| Cálculo da nota | `motor/motor.py` |
| Fonte de cada indicador | `pipeline/fontes.yaml` |
| Transformação dos dados brutos | `pipeline/montar.py` |
| Datas de incumprimento, crises e conflitos | `pipeline/eventos.py`, `dados/eventos_auto.yaml`, `resultados/crises.csv` |
| Teste histórico | `pipeline/backtest.py`; conclusões em `docs/backtest_conclusoes.md` |
| Teste dos pesos | `pipeline/sensibilidade.py` |
| Mudanças de cada versão | `docs/alteracoes_v*.md` |

## O que vale a pena rever

- Se os pesos e os limiares de `config/v{versao}.yaml` são defensáveis (ver `docs/` e a página «E se os pesos fossem
  outros?» do site).
- Se as regras de `pipeline/eventos.py` datam bem os incumprimentos e as crises (o backtest depende delas).
- Se os substitutos de `pipeline/fontes.yaml` (`tipo: substituicao`) medem o que dizem medir.
- Se o backtest tem fugas de informação: cada ano usa só dados publicados até esse ano?
"""


def pacote(raiz: pathlib.Path, ano: int, cfg: dict, destino: str | None = None) -> pathlib.Path:
    versao = cfg["versao"]
    if not (raiz / "cache" / "paises.json").exists():
        raise SystemExit("Sem dados brutos em cache/: correr primeiro `python -m pipeline baixar`.")
    hoje = dt.date.fromtimestamp((raiz / "cache" / "paises.json").stat().st_mtime).year
    commit = _git(raiz, "rev-parse", "--short", "HEAD")
    destino = pathlib.Path(destino) if destino else (
        raiz / "relatorios" / f"reproducao-v{versao}-{ano}-{dt.date.today().isoformat()}.zip")
    destino.parent.mkdir(parents=True, exist_ok=True)
    manifesto = io.StringIO()
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in ficheiros(raiz, ano, versao):
            rel = f.relative_to(raiz).as_posix()
            dados = f.read_bytes()
            z.writestr(rel, dados)
            manifesto.write(f"{hashlib.sha256(dados).hexdigest()}  {rel}\n")
        z.writestr("MANIFESTO.sha256", manifesto.getvalue())
        z.writestr("LEIA-ME.md", leia_me(ano, versao, hoje, commit))
        z.writestr("PACOTE.yaml", yaml.safe_dump({"versao": versao, "ano": ano, "dados_descarregados_em": hoje,
                                                  "commit": commit, "criado": dt.date.today().isoformat()},
                                                 allow_unicode=True, sort_keys=False))
    return destino


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def comparar(antigas: list[dict], novas: list[dict]) -> tuple[str, bool]:
    """Compara nota e classe final por país. Devolve (texto, tudo igual?)."""
    a = {l["iso3"]: l for l in antigas}
    n = {l["iso3"]: l for l in novas}
    difs, classes = [], []
    so_a, so_n = sorted(set(a) - set(n)), sorted(set(n) - set(a))
    maxd = 0.0
    for iso in sorted(set(a) & set(n)):
        sa, sn = _num(a[iso]["score"]), _num(n[iso]["score"])
        if (sa is None) != (sn is None):
            difs.append(f"- {iso}: nota publicada {a[iso]['score'] or '—'}, recalculada {n[iso]['score'] or '—'}")
        elif sa is not None:
            d = abs(sa - sn)
            maxd = max(maxd, d)
            if d >= TOLERANCIA:
                difs.append(f"- {iso}: nota publicada {sa:.1f}, recalculada {sn:.1f}")
        if str(a[iso]["classe_final"]) != str(n[iso]["classe_final"]):
            classes.append(f"- {iso}: {a[iso]['classe_final']} → {n[iso]['classe_final']}")
    ok = not (difs or classes or so_a or so_n)
    linhas = [f"Países comparados: {len(set(a) & set(n))}. Maior diferença de nota: {maxd:.3f}."]
    if so_a or so_n:
        linhas.append(f"Só no publicado: {', '.join(so_a) or '—'}. Só no recalculado: {', '.join(so_n) or '—'}.")
    if difs:
        linhas += [f"Notas diferentes ({len(difs)}):", *difs]
    if classes:
        linhas += [f"Classes diferentes ({len(classes)}):", *classes]
    linhas.append("Reprodução exata." if ok else "A reprodução não coincide.")
    return "\n".join(linhas), ok
