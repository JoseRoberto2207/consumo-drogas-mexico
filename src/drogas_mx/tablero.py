"""Genera el tablero interactivo (una sola página HTML, sin dependencias externas).

Uso:
    python -m drogas_mx.tablero      # -> tablero/index.html

Lee las tablas de ``data/processed`` (generadas por ``python -m drogas_mx.comparacion``)
e incrusta los datos en la plantilla ``templates/tablero.html``.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from drogas_mx.config import PROCESSED_DIR, PROJECT_ROOT

TEMPLATE = Path(__file__).parent / "templates" / "tablero.html"
OUT_PATH = PROJECT_ROOT / "tablero" / "index.html"

SUSTANCIAS = [
    "Cualquier droga ilegal",
    "Cannabis",
    "Cocaína (incluye crack)",
    "Estimulantes tipo anfetamínico",
    "Alucinógenos",
    "Inhalables",
    "Crack",
    "Heroína",
    "Fentanilo",
    "Otras drogas",
    "Cannabinoides sintéticos",
]
KEYS = ["sustancia", "periodo", "dominio"]


def _r(x: float, nd: int = 2) -> float | None:
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), nd)


def construir_datos() -> list[dict]:
    comp = pd.read_csv(PROCESSED_DIR / "comparacion_2016_2025.csv")
    t25 = pd.read_csv(PROCESSED_DIR / "prevalencias_region_2025.csv")
    # Indicadores que solo existen en 2025 (fentanilo) se agregan sin dato 2016.
    solo25 = t25.merge(comp[KEYS], on=KEYS, how="left", indicator=True)
    solo25 = solo25[solo25["_merge"].eq("left_only")]

    filas = []
    for r in comp.itertuples():
        if r.sustancia not in SUSTANCIAS:
            continue
        filas.append(
            {
                "s": r.sustancia, "p": r.periodo, "d": r.dominio,
                "a": [_r(r.pct_2016), _r(r.ic_inf_2016), _r(r.ic_sup_2016), r.confiabilidad_2016],
                "b": [_r(r.pct_2025), _r(r.ic_inf_2025), _r(r.ic_sup_2025), r.confiabilidad_2025],
                "c": [_r(r.cambio_pp), _r(r.cambio_ic_inf), _r(r.cambio_ic_sup)],
                "pv": _r(r.p_valor, 4), "t": r.tendencia, "ti": r.tendencia_inst,
            }
        )  # fmt: skip
    for r in solo25.itertuples():
        if r.sustancia not in SUSTANCIAS:
            continue
        filas.append(
            {
                "s": r.sustancia, "p": r.periodo, "d": r.dominio, "a": None,
                "b": [_r(r.pct), _r(r.ic_inf), _r(r.ic_sup), r.confiabilidad],
                "c": None, "pv": None, "t": "sin dato 2016", "ti": "sin dato 2016",
            }
        )  # fmt: skip
    return filas


def _fmt(x: float) -> str:
    return f"{x:.1f}"


def render(filas: list[dict]) -> str:
    def fila(s, p, d="Nacional"):
        return next(f for f in filas if f["s"] == s and f["p"] == p and f["d"] == d)

    vida = fila("Cualquier droga ilegal", "alguna vez")
    anio = fila("Cualquier droga ilegal", "último año")
    cdmx = fila("Cualquier droga ilegal", "alguna vez", "Ciudad de México")
    reemplazos = {
        "__DATA__": json.dumps(filas, ensure_ascii=False, separators=(",", ":")),
        "__SUSTANCIAS__": json.dumps(SUSTANCIAS, ensure_ascii=False),
        "__VIDA_2016__": _fmt(vida["a"][0]),
        "__VIDA_2025__": _fmt(vida["b"][0]),
        "__VIDA_CAMBIO__": _fmt(vida["c"][0]),
        "__ANIO_2016__": _fmt(anio["a"][0]),
        "__ANIO_2025__": _fmt(anio["b"][0]),
        "__CDMX_2016__": _fmt(cdmx["a"][0]),
        "__CDMX_2025__": _fmt(cdmx["b"][0]),
        "__FECHA__": date.today().strftime("%d/%m/%Y"),
    }
    html = TEMPLATE.read_text(encoding="utf-8")
    for k, v in reemplazos.items():
        html = html.replace(k, v)
    return html


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(render(construir_datos()), encoding="utf-8")
    print(f"Tablero: {OUT_PATH} ({OUT_PATH.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
