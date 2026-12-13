import pathlib

from motor.config import carregar_config
from pipeline.sensibilidade import ESQUEMAS, aplicar, spearman


def test_esquemas_de_pesos_somam_100():
    cfg = carregar_config(pathlib.Path(__file__).parent.parent / "config" / "v8.0.yaml")
    for esq in ESQUEMAS:
        c = aplicar(cfg, esq)
        assert abs(sum(b["peso"] for b in c["blocos"].values()) - 100) < 1e-6, esq
        if esq != "atuais":
            assert c["versao"].endswith("-pesos-" + esq)


def test_spearman():
    assert abs(spearman(dict(a=1, b=2, c=3, d=4), dict(a=10, b=20, c=30, d=40)) - 1) < 1e-9
    assert abs(spearman(dict(a=1, b=2, c=3, d=4), dict(a=4, b=3, c=2, d=1)) + 1) < 1e-9


def test_substitutos_equivalentes_nao_baixam_cobertura():
    cfg = carregar_config(pathlib.Path(__file__).parent.parent / "config" / "v8.0.yaml")
    assert set(cfg["substitutos_equivalentes"]) == {"divida_externa", "ituc", "rsf"}
    assert cfg["fit_share"]["penalizacao"]["equivalente"] == 0.0
