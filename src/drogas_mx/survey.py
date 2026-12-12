"""Estimación de proporciones con diseño muestral complejo.

Implementa el estimador de razón ponderado con varianza por linealización de
Taylor (conglomerados últimos, con reemplazo), igual que ``svy: proportion`` de
Stata o ``svymean`` del paquete ``survey`` de R.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

Z_95 = 1.959963984540054


@dataclass(frozen=True)
class Estimate:
    """Proporción estimada (0-1) con su error estándar e IC al 95%."""

    p: float
    se: float
    ci_low: float
    ci_high: float
    n: int  # casos en la muestra
    population: float  # población que representa la estimación (suma de pesos con y=1)

    @property
    def cv(self) -> float:
        """Coeficiente de variación (se / p)."""
        return self.se / self.p if self.p > 0 else float("inf")

    @property
    def reliability(self) -> str:
        """Clasificación de confiabilidad usada en los informes de la ENCODAT."""
        if self.cv < 0.15:
            return "alta"
        if self.cv < 0.30:
            return "media"
        return "baja"


def proportion(
    y: pd.Series | np.ndarray,
    weights: pd.Series | np.ndarray,
    strata: pd.Series | np.ndarray,
    psu: pd.Series | np.ndarray,
    domain: pd.Series | np.ndarray | None = None,
) -> Estimate:
    """Estima la proporción de ``y == True`` en la población (o en un dominio).

    Para los dominios (por ejemplo, una región) se usa la muestra completa en el
    cálculo de la varianza, que es lo correcto en diseños complejos: filtrar la
    base antes subestima el error.

    El intervalo de confianza se calcula en escala logit, que no se sale de
    [0, 1] y es el que reporta el INSP (por eso los IC son asimétricos).
    """
    y_arr = np.asarray(y, dtype=float)
    w = np.asarray(weights, dtype=float)
    in_domain = np.ones(len(y_arr), bool) if domain is None else np.asarray(domain, bool)

    wd = np.where(in_domain, w, 0.0)
    total = wd.sum()
    if total <= 0:
        raise ValueError("El dominio no tiene casos con peso positivo.")
    wy = wd * y_arr
    p = wy.sum() / total

    # Variable linealizada del estimador de razón.
    z = (wy - p * wd) / total
    frame = pd.DataFrame({"h": np.asarray(strata), "u": np.asarray(psu), "z": z})
    psu_totals = frame.groupby(["h", "u"], sort=False)["z"].sum().reset_index()
    var = 0.0
    for _, g in psu_totals.groupby("h", sort=False):
        n_h = len(g)
        if n_h > 1:
            var += n_h / (n_h - 1) * float(((g["z"] - g["z"].mean()) ** 2).sum())
    se = float(np.sqrt(var))

    if 0 < p < 1:
        logit = np.log(p / (1 - p))
        half = Z_95 * se / (p * (1 - p))
        low, high = (1 / (1 + np.exp(-(logit + s * half))) for s in (-1, 1))
    else:
        low = high = p

    return Estimate(
        p=float(p),
        se=se,
        ci_low=float(low),
        ci_high=float(high),
        n=int(in_domain.sum()),
        population=float(wy.sum()),
    )
