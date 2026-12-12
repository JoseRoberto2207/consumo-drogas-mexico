"""Carga de la ENCODAT 2025 y construcción de indicadores de consumo de drogas.

Las definiciones siguen el Cuadro Suplementario 1 del informe oficial
("Indicadores de drogas"). La única regla agregada es una aproximación a la
"revisión cualitativa" que hizo el INSP sobre las respuestas abiertas, que no
viene en la base pública: no se cuenta como consumo cuando la persona dijo que
la sustancia solo la usó **untada o frotada** o **no como droga** (por ejemplo,
mariguanol o pomadas). Con esa regla las estimaciones coinciden con las
oficiales (ver ``validation.py``).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from drogas_mx.config import RAW_DIR, REGIONES_2025
from drogas_mx.survey import Estimate, proportion

CSV_PATH = RAW_DIR / "encodat2025" / "ENCODAT_2025_ADOLESCENTES_ADULTOS.csv"

WEIGHT = "ponde_f"
PSU = "mi_upm"

# Respuestas de "¿cómo ha usado...?" (sección DI3) que no cuentan como consumo.
MODOS_NO_CONSUMO = (7, 8)  # 7: untada o frotada, 8: no como droga
MODOS_TODOS = range(1, 10)


@dataclass(frozen=True)
class Droga:
    clave: str  # sufijo en las preguntas DI (di1{clave}, di6{clave}, ...)
    nombre: str


DROGAS: dict[str, Droga] = {
    d.clave: d
    for d in [
        Droga("a", "Cannabis"),
        Droga("b", "Cocaína"),
        Droga("c", "Crack"),
        Droga("d", "Alucinógenos"),
        Droga("e", "Inhalables"),
        Droga("f", "Heroína"),
        Droga("f1", "Fentanilo"),
        Droga("g", "Estimulantes tipo anfetamínico"),
        Droga("h", "Otras drogas"),
        Droga("i", "Cannabinoides sintéticos"),
    ]
}

# El informe oficial no incluye fentanilo (DI1F1) en "cualquier droga ilegal
# alguna vez", pero sí en "último año" (DI6F1). Se replica tal cual.
ILEGALES_ALGUNA_VEZ = ["a", "b", "c", "d", "e", "f", "g", "h", "i"]
ILEGALES_ULTIMO_ANIO = ["a", "b", "c", "d", "e", "f", "f1", "g", "h", "i"]


def load(path: Path = CSV_PATH) -> pd.DataFrame:
    """Lee la base individual y deja numéricas las columnas que se usan."""
    if not path.exists():
        raise FileNotFoundError(
            f"No existe {path}. Descárgalo con: python -m drogas_mx.download encodat2025"
        )
    df = pd.read_csv(path, low_memory=False)
    used = [c for c in df.columns if re.match(r"^(di[136]|ds[23]$|region$|estrato$)", c)]
    df[used] = df[used].apply(pd.to_numeric, errors="coerce")
    df[WEIGHT] = pd.to_numeric(df[WEIGHT], errors="coerce")
    df = df.copy()  # consolida los bloques internos tras convertir ~900 columnas
    # Estratos de varianza: región x estrato (los UPM están anidados en ambos).
    return df.assign(
        estrato_var=df["region"] * 10 + df["estrato"],
        region_nombre=df["region"].map(REGIONES_2025),
    )


def _modo(df: pd.DataFrame, clave: str, k: int) -> pd.Series:
    """True si la persona reportó el modo de uso ``k`` en alguna de sus menciones.

    Los nombres no son uniformes en la base: ``di3a1_7``, ``di3f1_07`` (heroína)
    y ``di3f1_1_7`` (fentanilo).
    """
    pattern = re.compile(rf"di3{clave}_?[12]_0?{k}")
    cols = [c for c in df.columns if pattern.fullmatch(c)]
    if not cols:
        return pd.Series(False, index=df.index)
    return df[cols].eq(1).any(axis=1)


def alguna_vez(df: pd.DataFrame, clave: str) -> pd.Series:
    """Consumo alguna vez en la vida de una droga (DI1 = Sí, sin usos no recreativos)."""
    reporta = df[f"di1{clave}"].eq(1)
    otros = [k for k in MODOS_TODOS if k not in MODOS_NO_CONSUMO]
    uso_valido = pd.concat([_modo(df, clave, k) for k in otros], axis=1).any(axis=1)
    solo_no_consumo = (
        pd.concat([_modo(df, clave, k) for k in MODOS_NO_CONSUMO], axis=1).any(axis=1)
        & ~uso_valido
    )
    return reporta & ~solo_no_consumo


def ultimo_anio(df: pd.DataFrame, clave: str) -> pd.Series:
    """Consumo en los últimos 12 meses (DI6 entre 1 y 5)."""
    return df[f"di6{clave}"].between(1, 5)


def indicadores(df: pd.DataFrame) -> pd.DataFrame:
    """Tabla con un indicador booleano por columna, una fila por persona."""
    out: dict[str, pd.Series] = {}
    for clave, droga in DROGAS.items():
        out[f"{droga.nombre} | alguna vez"] = alguna_vez(df, clave)
        out[f"{droga.nombre} | último año"] = ultimo_anio(df, clave)
    # En los informes, "cocaína" incluye crack.
    out["Cocaína (incluye crack) | alguna vez"] = alguna_vez(df, "b") | alguna_vez(df, "c")
    out["Cocaína (incluye crack) | último año"] = ultimo_anio(df, "b") | ultimo_anio(df, "c")
    out["Cualquier droga ilegal | alguna vez"] = pd.concat(
        [alguna_vez(df, c) for c in ILEGALES_ALGUNA_VEZ], axis=1
    ).any(axis=1)
    out["Cualquier droga ilegal | último año"] = pd.concat(
        [ultimo_anio(df, c) for c in ILEGALES_ULTIMO_ANIO], axis=1
    ).any(axis=1)
    return pd.DataFrame(out, index=df.index)


def estimar(df: pd.DataFrame, y: pd.Series, domain: pd.Series | None = None) -> Estimate:
    return proportion(y, df[WEIGHT], df["estrato_var"], df[PSU], domain)


def prevalencias_por_region(df: pd.DataFrame, ind: pd.DataFrame | None = None) -> pd.DataFrame:
    """Prevalencias (%) nacionales y por región para todos los indicadores."""
    ind = indicadores(df) if ind is None else ind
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
                    "ic_inf": 100 * e.ci_low,
                    "ic_sup": 100 * e.ci_high,
                    "poblacion": e.population,
                    "n_muestra": e.n,
                    "cv": e.cv,
                    "confiabilidad": e.reliability,
                }
            )
    return pd.DataFrame(rows)


def main() -> None:
    from drogas_mx.config import PROCESSED_DIR

    df = load()
    tabla = prevalencias_por_region(df)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    out = PROCESSED_DIR / "prevalencias_region_2025.csv"
    tabla.to_csv(out, index=False, float_format="%.4f")
    print(f"Guardado: {out} ({len(tabla)} filas)")


if __name__ == "__main__":
    main()
