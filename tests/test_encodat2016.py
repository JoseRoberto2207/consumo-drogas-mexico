import pandas as pd
import pytest

from drogas_mx import encodat2016 as e16
from drogas_mx.config import ENTIDAD_A_REGION

TOLERANCIA_PP = 0.5


def test_cuenta_el_consumo_de_cualquiera_de_los_dos_bloques():
    df = pd.DataFrame({"di1a": [1, 2, 2, None], "di1a2": [None, 1, 2, None]})
    assert e16.alguna_vez(df, "a").tolist() == [True, True, False, False]


def test_codigos_2016_de_uso_no_recreativo_son_6_y_7():
    df = pd.DataFrame(
        {
            "di1a": [1, 1, 1, 1],
            "di3aaa": [6, 7, 4, 6],  # untada, no como droga, fumada, untada
            "di3aab": [None, None, None, 4],  # ...y además fumada
        }
    )
    assert e16.alguna_vez(df, "a").tolist() == [False, False, True, True]


def test_ultimo_anio_incluye_a_quien_inicio_en_los_ultimos_12_meses():
    # di6 no se pregunta a quien respondió di5_1 = Sí.
    df = pd.DataFrame({"di6a": [1, 2, None, None], "di5a_1": [2, 2, 1, None]})
    assert e16.ultimo_anio(df, "a").tolist() == [True, False, True, False]


def test_todas_las_entidades_tienen_region():
    assert sorted(ENTIDAD_A_REGION) == list(range(1, 33))
    assert set(ENTIDAD_A_REGION.values()) == set(range(1, 10))


@pytest.mark.skipif(
    not (e16.INDIVIDUAL_CSV.exists() and e16.HOGAR_CSV.exists()),
    reason="requiere descargar la ENCODAT 2016-2017",
)
def test_estimaciones_2016_coinciden_con_el_informe_oficial():
    from drogas_mx.validation import comparar

    tabla = comparar(e16.prevalencias_por_region(e16.load()), 2016)
    peor = tabla.loc[tabla["diferencia_pp"].abs().idxmax()]
    assert abs(peor["diferencia_pp"]) <= TOLERANCIA_PP, peor.to_dict()
