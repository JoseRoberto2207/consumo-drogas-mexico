"""Carga de la ENCODAT 2016-2017 e indicadores comparables con 2025.

Diferencias con la base 2025 que hay que manejar:

- CSV separado por ``;``, con decimales con coma y BOM.
- Las preguntas de drogas vienen en dos bloques del cuestionario: ``di1a`` y
  ``di1a2`` (y sus preguntas de modo de uso ``di3aaa`` / ``di3aa2a``). Se cuenta el
  consumo si la persona dijo que sí en cualquiera de los dos.
- Códigos del modo de uso: 6 = untada o frotada, 7 = no como droga (en 2025 son 7 y 8).
- "Último año": ``di6`` es Sí/No y **no se pregunta** a quien inició el consumo en
  los últimos 12 meses (``di5_1`` = Sí); esas personas también cuentan.
- El diseño muestral (``est_var``, ``code_upm``) está en la base de hogares; el
  hogar es el ``id_pers`` sin los dos últimos caracteres.
- No hay variable de región: se construye desde la entidad (``ENTIDAD_A_REGION``).
- Ni fentanilo ni "último año" de cannabinoides sintéticos existen en 2016.
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

from drogas_mx.config import ENTIDAD_A_REGION, RAW_DIR, REGIONES_2025
from drogas_mx.prevalencias import tabla_por_region

DIR = RAW_DIR / "encodat2016"
INDIVIDUAL_CSV = DIR / "ENCODAT_2016_2017_Individual.csv"
HOGAR_CSV = DIR / "ENCODAT_2016_2017_Hogar.csv"

MODOS_NO_CONSUMO = (6, 7)  # untada o frotada, no como droga
MODOS_VALIDOS = (1, 2, 3, 4, 5, 9)

DROGAS: dict[str, str] = {
    "a": "Cannabis",
    "b": "Cocaína",
    "c": "Crack",
    "d": "Alucinógenos",
    "e": "Inhalables",
    "f": "Heroína",
    "g": "Estimulantes tipo anfetamínico",
    "h": "Otras drogas",
    "i": "Cannabinoides sintéticos",
}
ILEGALES = list(DROGAS)


def _read(path: Path, **kwargs) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"No existe {path}. Descárgalo con: python -m drogas_mx.download encodat2016"
        )
    return pd.read_csv(path, sep=";", encoding="utf-8-sig", low_memory=False, **kwargs)


def _numeric(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s.astype(str).str.replace(",", ".", regex=False), errors="coerce")


def load(individual: Path = INDIVIDUAL_CSV, hogar: Path = HOGAR_CSV) -> pd.DataFrame:
    df = _read(individual, dtype=str)
    diseno = _read(hogar, dtype=str, usecols=["id_hogar", "est_var", "code_upm"])

    used = [c for c in df.columns if re.match(r"^(di[13]|di5._1$|di6|ds[23]$|entidad$|ponde_ss$)", c)]
    num = pd.concat({c: _numeric(df[c]) for c in used}, axis=1)
    df = pd.concat([df.drop(columns=used), num], axis=1).copy()
    df = df.assign(id_hogar=df["id_pers"].str.slice(0, -2))
    df = df.merge(diseno, on="id_hogar", how="left", validate="many_to_one")
    if df["code_upm"].isna().any():
        raise ValueError("Hay personas sin hogar en la base de diseño muestral.")

    region = df["entidad"].astype(int).map(ENTIDAD_A_REGION)
    return df.assign(
        peso=df["ponde_ss"],
        estrato_var=df["est_var"],
        upm=df["code_upm"],
        region=region,
        region_nombre=region.map(REGIONES_2025),
    )


def _col(df: pd.DataFrame, name: str) -> pd.Series:
    return df[name] if name in df.columns else pd.Series(float("nan"), index=df.index)


def alguna_vez(df: pd.DataFrame, clave: str) -> pd.Series:
    """Sí en ``di1{x}`` o ``di1{x}2``, excepto si solo se usó untada o "no como droga"."""
    reporta = _col(df, f"di1{clave}").eq(1) | _col(df, f"di1{clave}2").eq(1)
    modos = [c for c in df.columns if re.fullmatch(rf"di3{clave}[abc]2?[ab]", c)]
    if not modos:
        return reporta
    m = df[modos]
    solo_no_consumo = m.isin(MODOS_NO_CONSUMO).any(axis=1) & ~m.isin(MODOS_VALIDOS).any(axis=1)
    return reporta & ~solo_no_consumo


def ultimo_anio(df: pd.DataFrame, clave: str) -> pd.Series:
    """Sí en ``di6{x}`` o inicio del consumo en los últimos 12 meses (``di5{x}_1``)."""
    return _col(df, f"di6{clave}").eq(1) | _col(df, f"di5{clave}_1").eq(1)


def indicadores(df: pd.DataFrame) -> pd.DataFrame:
    out: dict[str, pd.Series] = {}
    for clave, nombre in DROGAS.items():
        out[f"{nombre} | alguna vez"] = alguna_vez(df, clave)
        if f"di6{clave}" in df.columns:
            out[f"{nombre} | último año"] = ultimo_anio(df, clave)
    out["Cocaína (incluye crack) | alguna vez"] = alguna_vez(df, "b") | alguna_vez(df, "c")
    out["Cocaína (incluye crack) | último año"] = ultimo_anio(df, "b") | ultimo_anio(df, "c")
    out["Cualquier droga ilegal | alguna vez"] = pd.concat(
        [alguna_vez(df, c) for c in ILEGALES], axis=1
    ).any(axis=1)
    out["Cualquier droga ilegal | último año"] = pd.concat(
        [ultimo_anio(df, c) for c in ILEGALES], axis=1
    ).any(axis=1)
    return pd.DataFrame(out, index=df.index)


def prevalencias_por_region(df: pd.DataFrame, ind: pd.DataFrame | None = None) -> pd.DataFrame:
    return tabla_por_region(df, indicadores(df) if ind is None else ind)


def main() -> None:
    from drogas_mx.config import PROCESSED_DIR

    tabla = prevalencias_por_region(load())
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    out = PROCESSED_DIR / "prevalencias_region_2016.csv"
    tabla.to_csv(out, index=False, float_format="%.4f")
    print(f"Guardado: {out} ({len(tabla)} filas)")


if __name__ == "__main__":
    main()
