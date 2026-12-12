"""Carregamento e validação da configuração do método."""
from __future__ import annotations

import copy
import pathlib

import yaml

from .escalas import validar_escala


class ErroConfig(ValueError):
    pass


def _fundir(base: dict, extra: dict) -> dict:
    """Fusão profunda: dicionários fundem-se, outros valores substituem; None apaga a chave."""
    for chave, valor in extra.items():
        if valor is None:
            base.pop(chave, None)
        elif isinstance(valor, dict) and isinstance(base.get(chave), dict):
            _fundir(base[chave], valor)
        else:
            base[chave] = copy.deepcopy(valor)
    return base


def carregar_config(caminho: str | pathlib.Path) -> dict:
    caminho = pathlib.Path(caminho)
    dados = yaml.safe_load(caminho.read_text(encoding="utf-8"))
    herda = dados.pop("herda", None)
    if herda:
        base = carregar_config(caminho.parent / herda)
        dados = _fundir(base, dados)
    validar_config(dados)
    return dados


def _soma(itens: dict) -> float:
    return sum(float(i["peso"]) for i in itens.values())


def validar_config(cfg: dict) -> None:
    erros: list[str] = []
    ids: set[str] = set()
    for bid, bloco in cfg["blocos"].items():
        s = _soma(bloco["indicadores"])
        if abs(s - 100) > 1e-6:
            erros.append(f"Bloco {bid}: pesos internos somam {s}, não 100")
        for lid, linha in bloco["indicadores"].items():
            folhas = linha["sub"] if "sub" in linha else {lid: linha}
            if "sub" in linha:
                s = _soma(linha["sub"])
                if abs(s - 100) > 1e-6:
                    erros.append(f"{bid}.{lid}: sub-pesos somam {s}, não 100")
                if lid in ids:
                    erros.append(f"Id duplicado: {lid}")
                ids.add(lid)
            for fid, folha in folhas.items():
                if fid in ids and fid != lid:
                    erros.append(f"Id duplicado: {fid}")
                ids.add(fid)
                if "escala" not in folha:
                    erros.append(f"{fid}: sem escala")
                    continue
                if folha.get("janela") not in cfg["janelas"]:
                    erros.append(f"{fid}: janela desconhecida {folha.get('janela')!r}")
                try:
                    validar_escala(folha["escala"])
                except ValueError as e:
                    erros.append(f"{fid}: {e}")
    if cfg.get("construto") == "unico":
        s = sum(float(b["peso"]) for b in cfg["blocos"].values())
        if abs(s - 100) > 1e-6:
            erros.append(f"Pesos dos blocos somam {s}, não 100")
    for pid, perfil in cfg["perfis"].items():
        for ind in perfil.get("nao_aplicavel", []):
            if ind not in ids:
                erros.append(f"Perfil {pid}: indicador desconhecido {ind}")
        for v in perfil.get("vetos_nao_aplicaveis", []):
            if v not in cfg["vetos"]:
                erros.append(f"Perfil {pid}: veto desconhecido {v}")
    if erros:
        raise ErroConfig("Configuração inválida:\n  " + "\n  ".join(erros))
