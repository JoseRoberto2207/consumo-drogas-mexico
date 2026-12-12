import pandas as pd
import pytest

from drogas_mx.comparacion import comparar


def _tabla(pct, ee, ic, dominio="Nacional"):
    return pd.DataFrame(
        [
            {
                "sustancia": "Cannabis",
                "periodo": "alguna vez",
                "dominio": dominio,
                "pct": pct,
                "ee": ee,
                "ic_inf": ic[0],
                "ic_sup": ic[1],
                "confiabilidad": "alta",
            }
        ]
    )


def test_aumento_claro_es_significativo_con_ambos_criterios():
    r = comparar(_tabla(10, 0.5, (9, 11)), _tabla(14, 0.5, (13, 15))).iloc[0]
    assert r.cambio_pp == pytest.approx(4)
    assert r.p_valor < 0.001
    assert r.tendencia == r.tendencia_inst == "aumento"


def test_traslape_es_mas_conservador_que_la_prueba_z():
    # Diferencia de 2 pp con ee de 0.6 en cada año: z = 2.36 (p < 0.05), pero los IC se traslapan.
    r = comparar(_tabla(10, 0.6, (8.8, 11.2)), _tabla(12, 0.6, (10.8, 13.2))).iloc[0]
    assert r.tendencia == "aumento"
    assert r.tendencia_inst == "sin cambio significativo"
    assert not r.criterios_coinciden


def test_sin_casos_no_es_evaluable():
    r = comparar(_tabla(0.1, 0.05, (0.03, 0.3)), _tabla(0.0, 0.0, (0, 0))).iloc[0]
    assert r.tendencia == r.tendencia_inst == "no evaluable (sin casos)"


def test_noroccidental_lleva_nota_de_sinaloa():
    r = comparar(
        _tabla(10, 0.5, (9, 11), "Noroccidental"), _tabla(10, 0.5, (9, 11), "Noroccidental")
    ).iloc[0]
    assert "Sinaloa" in r.nota
