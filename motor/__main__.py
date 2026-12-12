"""Linha de comandos.

    python -m motor analisar dados/exemplaria.yaml
    python -m motor analisar dados/exemplaria.yaml --config config/v7-rascunho.yaml
    python -m motor validar config/v6.7.yaml
"""
from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import subprocess
import sys

import yaml

from .config import carregar_config
from .motor import analisar
from .relatorio import gerar_markdown, para_json

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="motor", description="Sistema de Análise de País — motor de cálculo")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("analisar", help="analisar um país a partir de um ficheiro de dados YAML")
    a.add_argument("dados")
    a.add_argument("--config", default=str(RAIZ / "config" / "v6.7.yaml"))
    a.add_argument("--saida", default=str(RAIZ / "relatorios"))
    a.add_argument("--html", action="store_true", help="gerar também HTML (requer pandoc)")
    v = sub.add_parser("validar", help="validar uma configuração")
    v.add_argument("config")
    args = ap.parse_args(argv)

    if args.cmd == "validar":
        cfg = carregar_config(args.config)
        print(f"Configuração v{cfg['versao']} válida.")
        return 0

    cfg = carregar_config(args.config)
    pais = yaml.safe_load(pathlib.Path(args.dados).read_text(encoding="utf-8"))
    r = analisar(pais, cfg)
    md = gerar_markdown(r, cfg)
    saida = pathlib.Path(args.saida)
    saida.mkdir(parents=True, exist_ok=True)
    base = saida / f"{pathlib.Path(args.dados).stem}_v{cfg['versao'].replace('.', '-')}"
    base.with_suffix(".md").write_text(md, encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(para_json(r), ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    if args.html:
        if shutil.which("pandoc"):
            css = RAIZ / "docs" / "estilo.css"
            cmd = ["pandoc", str(base.with_suffix(".md")), "-s", "--metadata", f"title={r['pais']} — v{cfg['versao']}",
                   "-o", str(base.with_suffix(".html"))]
            if css.exists():
                cmd += ["--embed-resources", "--css", str(css)]
            subprocess.run(cmd, check=True)
        else:
            print("pandoc não encontrado: HTML não gerado", file=sys.stderr)
    print(md.split("## Scores por bloco")[0])
    print(f"Relatório: {base.with_suffix('.md')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
