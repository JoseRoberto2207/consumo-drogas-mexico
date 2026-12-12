import numpy as np
import pytest

from drogas_mx.survey import proportion


def _srs(y):
    """Muestra aleatoria simple: un estrato, cada caso es su propia UPM, pesos iguales."""
    n = len(y)
    return proportion(y, np.ones(n), np.zeros(n), np.arange(n))


def test_muestreo_simple_reproduce_la_formula_binomial():
    y = np.array([1] * 30 + [0] * 70)
    e = _srs(y)
    assert e.p == pytest.approx(0.30)
    assert e.se == pytest.approx(np.sqrt(0.3 * 0.7 / 99))


def test_los_pesos_cambian_la_proporcion():
    y = np.array([1, 0, 0, 0])
    w = np.array([3.0, 1.0, 1.0, 1.0])
    e = proportion(y, w, np.zeros(4), np.arange(4))
    assert e.p == pytest.approx(0.5)
    assert e.population == pytest.approx(3.0)


def test_dominio_da_la_media_ponderada_del_subgrupo():
    rng = np.random.default_rng(0)
    y = rng.random(500) < 0.2
    w = rng.uniform(1, 5, 500)
    grupo = rng.random(500) < 0.4
    e = proportion(y, w, np.zeros(500), np.arange(500), domain=grupo)
    assert e.p == pytest.approx((w * y)[grupo].sum() / w[grupo].sum())
    assert e.n == grupo.sum()


def test_conglomerados_aumentan_el_error():
    # Mismos datos, pero agrupados en UPM homogéneas: la varianza debe crecer.
    y = np.repeat([1, 0, 1, 0, 0, 0, 1, 0, 0, 0], 10)
    n = len(y)
    simple = proportion(y, np.ones(n), np.zeros(n), np.arange(n))
    agrupado = proportion(y, np.ones(n), np.zeros(n), np.repeat(np.arange(10), 10))
    assert agrupado.se > simple.se


def test_intervalo_logit_es_valido_y_asimetrico():
    y = np.array([1] * 3 + [0] * 97)
    e = _srs(y)
    assert 0 < e.ci_low < e.p < e.ci_high < 1
    assert (e.ci_high - e.p) > (e.p - e.ci_low)


@pytest.mark.parametrize(("cv", "esperado"), [(0.10, "alta"), (0.20, "media"), (0.40, "baja")])
def test_confiabilidad_segun_cv(cv, esperado):
    from drogas_mx.survey import Estimate

    e = Estimate(p=0.1, se=0.1 * cv, ci_low=0, ci_high=1, n=1, population=1)
    assert e.reliability == esperado
