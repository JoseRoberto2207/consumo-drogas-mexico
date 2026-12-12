"""Rutas del proyecto y catálogo de archivos de las fuentes de datos."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

INSP_BASE_URL = "https://encuestas.insp.mx/repositorio/encuestas"


@dataclass(frozen=True)
class RemoteFile:
    """Un archivo publicado en el repositorio de encuestas del INSP.

    El portal no expone URLs directas: cada archivo se pide con un POST a la
    página de descargas de la encuesta, y el nombre del campo enviado es
    ``"ArchId" + base64(ruta_del_archivo)``.
    """

    survey: str  # carpeta de la encuesta en el portal, p. ej. "ENCODAT2025"
    path: str  # ruta interna del archivo dentro del repositorio del INSP

    @property
    def filename(self) -> str:
        return self.path.rsplit("/", 1)[-1]

    @property
    def page_url(self) -> str:
        return f"{INSP_BASE_URL}/{self.survey}/descargas.php"


_E25 = "Bases de datos de ENCODAT 2025"
_E16 = "Bases de datos de ENCODAT 2016 2017"

ENCODAT_2025: dict[str, RemoteFile] = {
    "individual_csv": RemoteFile(
        "ENCODAT2025",
        f"{_E25}/02-Cuestionario individual/ENCODAT_2025_ADOLESCENTES_ADULTOS.csv.csv.zip",
    ),
    "individual_catalogo": RemoteFile(
        "ENCODAT2025",
        f"{_E25}/02-Cuestionario individual/ENCODAT_2025_ADOLESCENTES_ADULTOS.Catálogo.xlsx",
    ),
    "individual_cuestionario": RemoteFile(
        "ENCODAT2025",
        f"{_E25}/02-Cuestionario individual/CUESTIONARIO_ADOLESCENTES_ADULTOS_2025.Cuestionarios.pdf",
    ),
    "hogar_csv": RemoteFile(
        "ENCODAT2025",
        f"{_E25}/01-Cuestionario de Hogar/01-Información sobre el hogar/ENCODAT_2025_HOGAR.csv.csv.zip",
    ),
    "hogar_catalogo": RemoteFile(
        "ENCODAT2025",
        f"{_E25}/01-Cuestionario de Hogar/01-Información sobre el hogar/ENCODAT_2025_HOGAR.Catálogo.xlsx",
    ),
}

ENCODAT_2016: dict[str, RemoteFile] = {
    "individual_csv": RemoteFile(
        "ENCODAT2016",
        f"{_E16}/02-Cuestionario individual/ENCODAT_2016_2017_Individual.csv.csv.zip",
    ),
    "individual_catalogo": RemoteFile(
        "ENCODAT2016",
        f"{_E16}/02-Cuestionario individual/ENCODAT_2016_2017_Individual.Catálogo.xlsx",
    ),
    "individual_cuestionario": RemoteFile(
        "ENCODAT2016",
        f"{_E16}/02-Cuestionario individual/cuestionario_encodat_individual_2016_2017.Cuestionarios.pdf",
    ),
    # La base individual de 2016 no trae el diseño muestral; está en la de hogares.
    "hogar_csv": RemoteFile(
        "ENCODAT2016",
        f"{_E16}/01-Cuestionario de Hogar/01-Información sobre el hogar/ENCODAT_2016_2017_Hogar.csv.csv.zip",
    ),
    "hogar_catalogo": RemoteFile(
        "ENCODAT2016",
        f"{_E16}/01-Cuestionario de Hogar/01-Información sobre el hogar/ENCODAT_2016_2017_Hogar.Catálogo.xlsx",
    ),
}

# Entidad (clave INEGI) -> región ENCODAT 2025. Sinaloa (25) se asigna a la región
# Noroccidental, como en las cifras 2016 del informe 2025; en 2025 no se encuestó.
ENTIDAD_A_REGION: dict[int, int] = {
    2: 1, 3: 1, 26: 1,
    8: 2, 10: 2, 25: 2,
    5: 3, 19: 3,
    24: 4, 28: 4,
    1: 5, 6: 5, 14: 5, 18: 5, 32: 5,
    9: 6,
    11: 7, 13: 7, 15: 7, 17: 7, 21: 7, 22: 7, 29: 7,
    12: 8, 16: 8, 20: 8, 30: 8,
    4: 9, 7: 9, 23: 9, 27: 9, 31: 9,
}  # fmt: skip

DATASETS: dict[str, dict[str, RemoteFile]] = {
    "encodat2025": ENCODAT_2025,
    "encodat2016": ENCODAT_2016,
}

# Regiones de la ENCODAT 2025 (variable ``region``). Etiquetas tomadas del
# catálogo oficial (hoja VALORES); entidades verificadas contra los microdatos.
# Sinaloa (25) no aparece en la base individual 2025.
REGIONES_2025: dict[int, str] = {
    1: "Península Norte",  # Baja California, Baja California Sur, Sonora
    2: "Noroccidental",  # Chihuahua, Durango
    3: "Norcentral",  # Coahuila, Nuevo León
    4: "Nororiental",  # San Luis Potosí, Tamaulipas
    5: "Occidental",  # Aguascalientes, Colima, Jalisco, Nayarit, Zacatecas
    6: "Ciudad de México",
    7: "Centro",  # Gto., Hgo., Edomex, Mor., Pue., Qro., Tlax.
    8: "Centro Sur",  # Guerrero, Michoacán, Oaxaca, Veracruz
    9: "Sur",  # Campeche, Chiapas, Quintana Roo, Tabasco, Yucatán
}
