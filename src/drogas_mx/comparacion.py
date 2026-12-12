"""Cambio en las prevalencias entre la ENCODAT 2016-2017 y la 2025.

Las dos encuestas son muestras independientes, así que la diferencia de
prevalencias tiene error estándar ``sqrt(ee_2016² + ee_2025²)``. Se reportan dos
criterios de significancia:

- ``tendencia``: prueba z bilateral de la diferencia (alfa = 0.05). Es el
  criterio estándar.
- ``tendencia_inst``: el que usa el informe del INSP, que solo da por
  significativo un cambio si los IC al 95% de ambos años **no se traslapan**. Es
  más conservador: puede pasar por alto cambios reales.

Uso:
    python -m drogas_mx.comparacion
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd

from drogas_mx import encodat2016, encodat2025
from drogas_mx.config import PROCESSED_DIR
from drogas_mx.survey import Z_95

KEYS = ["sustancia", "periodo", "dominio"]
OUT_PATH = PROCESSED_DIR / "comparacion_2016_2025.csv"

NOTA_SINALOA = (
    "En 2016 la región incluye Sinaloa; en 2025 Sinaloa no se encuestó por inseguridad."
)


def _p_valor(z: float) -> float:
    return math.erfc(abs(z) / math.sqrt(2))


def comparar(t2016: pd.DataFrame, t2025: pd.DataFrame) -> pd.DataFrame:
    """Une ambas tablas y calcula diferencia, IC, p-valor y dirección del cambio."""
    cols = KEYS + ["pct", "ee", "ic_inf", "ic_sup", "confiabilidad"]
    m = t2016[cols].merge(t2025[cols], on=KEYS, suffixes=("_2016", "_2025"), validate="one_to_one")

    m["cambio_pp"] = m["pct_2025"] - m["pct_2016"]
    ee = np.sqrt(m["ee_2016"] ** 2 + m["ee_2025"] ** 2)
    m["cambio_ic_inf"] = m["cambio_pp"] - Z_95 * ee
    m["cambio_ic_sup"] = m["cambio_pp"] + Z_95 * ee
    z = np.where(ee > 0, m["cambio_pp"] / ee, 0.0)
    m["p_valor"] = [_p_valor(v) for v in z]
    m["cambio_relativo_pct"] = np.where(
        m["pct_2016"] > 0, 100 * m["cambio_pp"] / m["pct_2016"], np.nan
    )

    significativo = m["p_valor"] < 0.05
    m["tendencia"] = np.select(
        [significativo & (m["cambio_pp"] > 0), significativo & (m["cambio_pp"] < 0)],
        ["aumento", "disminución"],
        default="sin cambio significativo",
    )
    sin_traslape = (m["ic_inf_2025"] > m["ic_sup_2016"]) | (m["ic_sup_2025"] < m["ic_inf_2016"])
    m["tendencia_inst"] = np.select(
        [sin_traslape & (m["cambio_pp"] > 0), sin_traslape & (m["cambio_pp"] < 0)],
        ["aumento", "disminución"],
        default="sin cambio significativo",
    )
    # Sin casos en la muestra el IC colapsa a [0, 0]: no se puede evaluar el cambio.
    sin_casos = m["pct_2016"].eq(0) | m["pct_2025"].eq(0)
    m.loc[sin_casos, ["tendencia", "tendencia_inst"]] = "no evaluable (sin casos)"
    m["criterios_coinciden"] = m["tendencia"].eq(m["tendencia_inst"])

    baja = m["confiabilidad_2016"].eq("baja") | m["confiabilidad_2025"].eq("baja")
    m["nota"] = np.where(m["dominio"].eq("Noroccidental"), NOTA_SINALOA, "")
    m.loc[baja, "nota"] = (
        m.loc[baja, "nota"] + " Alguna estimación tiene confiabilidad baja (CV ≥ 30%)."
    ).str.strip()
    return m


def main() -> None:
    t2016 = encodat2016.prevalencias_por_region(encodat2016.load())
    t2025 = encodat2025.prevalencias_por_region(encodat2025.load())
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    t2016.to_csv(PROCESSED_DIR / "prevalencias_region_2016.csv", index=False, float_format="%.4f")
    t2025.to_csv(PROCESSED_DIR / "prevalencias_region_2025.csv", index=False, float_format="%.4f")

    tabla = comparar(t2016, t2025)
    tabla.to_csv(OUT_PATH, index=False, float_format="%.4f")

    resumen = tabla[tabla["sustancia"].eq("Cualquier droga ilegal")][
        KEYS[1:] + ["pct_2016", "pct_2025", "cambio_pp", "p_valor", "tendencia", "tendencia_inst"]
    ]
    print(resumen.to_string(index=False, float_format="%.2f"))
    print(f"\nGuardado: {OUT_PATH} ({len(tabla)} filas)")


if __name__ == "__main__":
    main()
