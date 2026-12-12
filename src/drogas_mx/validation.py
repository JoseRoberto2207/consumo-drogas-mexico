"""Compara nuestras estimaciones con las cifras publicadas en el informe oficial.

La referencia son los cuadros del informe completo de la ENCODAT 2025 (INSP,
diciembre de 2025), que trae cifras de 2016 y 2025 con la misma definición de
regiones.

Uso:
    python -m drogas_mx.validation
"""

from __future__ import annotations

import pandas as pd

from drogas_mx import encodat2016, encodat2025
from drogas_mx.config import DATA_DIR, PROJECT_ROOT

REFERENCE_PATH = DATA_DIR / "reference" / "oficial_encodat.csv"
REPORT_PATH = PROJECT_ROOT / "docs" / "validacion.md"
KEYS = ["sustancia", "periodo", "dominio"]


def comparar(
    estimaciones: pd.DataFrame, anio: int, oficial: pd.DataFrame | None = None
) -> pd.DataFrame:
    oficial = pd.read_csv(REFERENCE_PATH) if oficial is None else oficial
    oficial = oficial[oficial["anio"].eq(anio)]
    merged = oficial.merge(
        estimaciones[KEYS + ["pct", "ic_inf", "ic_sup"]],
        on=KEYS,
        how="left",
        suffixes=("_oficial", "_nuestro"),
        validate="one_to_one",
    )
    if merged["pct_nuestro"].isna().any():
        faltan = merged.loc[merged["pct_nuestro"].isna(), KEYS].to_dict("records")
        raise KeyError(f"Indicadores sin estimación propia ({anio}): {faltan}")
    merged["diferencia_pp"] = merged["pct_nuestro"] - merged["pct_oficial"]
    return merged


def _seccion(tabla: pd.DataFrame, anio: int) -> list[str]:
    lines = [
        f"## ENCODAT {anio}",
        "",
        f"- Indicadores comparados: **{len(tabla)}**",
        f"- Diferencia absoluta máxima: **{tabla['diferencia_pp'].abs().max():.2f} pp**",
        f"- Diferencia absoluta promedio: **{tabla['diferencia_pp'].abs().mean():.2f} pp**",
        "",
        "| Cuadro | Sustancia | Periodo | Dominio | Oficial | IC oficial | Nuestro | IC nuestro | Dif. (pp) |",
        "|---|---|---|---|---:|---|---:|---|---:|",
    ]
    for r in tabla.itertuples():
        lines.append(
            f"| {r.cuadro} | {r.sustancia} | {r.periodo} | {r.dominio} | {r.pct_oficial:.1f} "
            f"| {r.ic_inf_oficial:.1f}-{r.ic_sup_oficial:.1f} | {r.pct_nuestro:.2f} "
            f"| {r.ic_inf_nuestro:.1f}-{r.ic_sup_nuestro:.1f} | {r.diferencia_pp:+.2f} |"
        )
    return lines + [""]


def _markdown(tablas: dict[int, pd.DataFrame]) -> str:
    lines = [
        "# Validación contra el informe oficial de la ENCODAT",
        "",
        "Generado con `python -m drogas_mx.validation`. Cifras en porcentaje de la",
        "población de 12 a 65 años. La referencia son los cuadros 1.1, 1.2, 1.5 y 1.7",
        "del informe completo de la ENCODAT 2025 (INSP, diciembre de 2025), que trae",
        "2016 y 2025 con la misma definición de regiones y redondea a un decimal.",
        "",
    ]
    for anio, tabla in tablas.items():
        lines += _seccion(tabla, anio)
    lines += [
        "## Por qué no coinciden al 100%",
        "",
        "El INSP revisó a mano las respuestas abiertas (nombres de sustancias) y",
        "reclasificó algunos casos; esa corrección no viene en la base pública. La",
        "aproximamos excluyendo a quienes solo usaron la sustancia untada o \"no como",
        "droga\". Las drogas médicas no se validan todavía: su revisión manual descartó",
        "medicamentos no psicoactivos (paracetamol, ibuprofeno…) que requieren una",
        "clasificación propia.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    tablas = {
        2016: comparar(encodat2016.prevalencias_por_region(encodat2016.load()), 2016),
        2025: comparar(encodat2025.prevalencias_por_region(encodat2025.load()), 2025),
    }
    REPORT_PATH.write_text(_markdown(tablas), encoding="utf-8")
    for anio, tabla in tablas.items():
        print(f"ENCODAT {anio}: {len(tabla)} indicadores, diferencia máxima "
              f"{tabla['diferencia_pp'].abs().max():.2f} pp")
    print(f"Reporte: {REPORT_PATH}")


if __name__ == "__main__":
    main()
