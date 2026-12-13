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


def test_rumo_dos_ultimos_10_anos():
    from pipeline.site import rumo
    subir = [(a, 50 + (a - 2015) * 1.0, "") for a in range(2015, 2026)]       # +10 por década
    assert rumo(subir, 2025)[0] == "a melhorar depressa"
    assert abs(rumo(subir, 2025)[1] - 10) < 1e-9
    plano = [(a, 60 + (0.5 if a % 2 else -0.5), "") for a in range(2015, 2026)]
    assert rumo(plano, 2025)[0] == "estável"
    descer = [(a, 70 - (a - 2015) * 0.5, "") for a in range(2015, 2026)]      # −5 por década
    assert rumo(descer, 2025)[0] == "a piorar"
    assert rumo(subir[-5:], 2025) is None                                       # poucos anos


def test_comparar_reproducao():
    from pipeline.reproducao import comparar
    a = [{"iso3": "AAA", "score": "70.0", "classe_final": "Moderado"}]
    assert comparar(a, [{"iso3": "AAA", "score": 70.01, "classe_final": "Moderado"}])[1]
    txt, ok = comparar(a, [{"iso3": "AAA", "score": 71.0, "classe_final": "Forte"}])
    assert not ok and "AAA" in txt
