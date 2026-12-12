"""Tablas de prevalencia nacionales y por región, comunes a todas las ediciones.

Cada módulo de encuesta (``encodat2025``, ``encodat2016``) entrega una base con
estas columnas estandarizadas, más una tabla de indicadores booleanos cuyas
columnas se llaman ``"<sustancia> | <periodo>"``:

- ``peso``: factor de expansión
- ``estrato_var`` y ``upm``: diseño muestral para la varianza
- ``region``: región ENCODAT 2025 (1-9)
"""

from __future__ import annotations

import pandas as pd

from drogas_mx.config import REGIONES_2025
from drogas_mx.survey import Estimate, proportion

COLUMNAS_DISENO = ("peso", "estrato_var", "upm", "region")


def estimar(df: pd.DataFrame, y: pd.Series, domain: pd.Series | None = None) -> Estimate:
    return proportion(y, df["peso"], df["estrato_var"], df["upm"], domain)


def tabla_por_region(df: pd.DataFrame, ind: pd.DataFrame) -> pd.DataFrame:
    """Prevalencias (%) nacionales y por región para todos los indicadores."""
    faltan = [c for c in COLUMNAS_DISENO if c not in df.columns]
    if faltan:
        raise KeyError(f"Faltan columnas de diseño: {faltan}")

    dominios: dict[str, pd.Series | None] = {"Nacional": None}
    dominios.update({nombre: df["region"].eq(r) for r, nombre in REGIONES_2025.items()})

    rows = []
    for col in ind.columns:
        sustancia, periodo = (s.strip() for s in col.split("|"))
        for nombre, mask in dominios.items():
            e = estimar(df, ind[col], mask)
            rows.append(
                {
                    "sustancia": sustancia,
                    "periodo": periodo,
                    "dominio": nombre,
                    "pct": 100 * e.p,
                    "ee": 100 * e.se,
                    "ic_inf": 100 * e.ci_low,
                    "ic_sup": 100 * e.ci_high,
                    "poblacion": e.population,
                    "n_muestra": e.n,
                    "cv": e.cv,
                    "confiabilidad": e.reliability,
                }
            )
    return pd.DataFrame(rows)
