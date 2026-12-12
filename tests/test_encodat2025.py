import pandas as pd
import pytest

from drogas_mx import encodat2025 as e25

TOLERANCIA_PP = 0.5


def _persona(**valores):
    base = {"di1a": 2, "di6a": None}
    base.update(valores)
    return base


def test_uso_solo_untado_o_no_como_droga_no_cuenta():
    df = pd.DataFrame(
        [
            _persona(di1a=1, di3a1_4=1),  # fumada -> cuenta
            _persona(di1a=1, di3a1_7=1),  # solo untada -> no cuenta
            _persona(di1a=1, di3a1_8=1),  # "no como droga" -> no cuenta
            _persona(di1a=1, di3a1_7=1, di3a2_4=1),  # untada y fumada -> cuenta
            _persona(di1a=1),  # sin modo reportado -> cuenta
            _persona(di1a=2),  # no
        ]
    )
    assert e25.alguna_vez(df, "a").tolist() == [True, False, False, True, True, False]


def test_reconoce_los_nombres_de_columna_de_heroina_y_fentanilo():
    df = pd.DataFrame(
        {"di1f": [1, 1], "di3f1_07": [1, 0], "di1f1": [1, 1], "di3f1_1_8": [0, 1]}
    )
    assert e25.alguna_vez(df, "f").tolist() == [False, True]
    assert e25.alguna_vez(df, "f1").tolist() == [True, False]


def test_ultimo_anio_usa_categorias_1_a_5():
    df = pd.DataFrame({"di6a": [1, 5, 6, None]})
    assert e25.ultimo_anio(df, "a").tolist() == [True, True, False, False]


@pytest.mark.skipif(not e25.CSV_PATH.exists(), reason="requiere descargar la ENCODAT 2025")
def test_estimaciones_coinciden_con_el_informe_oficial():
    from drogas_mx.validation import comparar

    tabla = comparar(e25.prevalencias_por_region(e25.load()), 2025)
    peor = tabla.loc[tabla["diferencia_pp"].abs().idxmax()]
    assert abs(peor["diferencia_pp"]) <= TOLERANCIA_PP, peor.to_dict()
