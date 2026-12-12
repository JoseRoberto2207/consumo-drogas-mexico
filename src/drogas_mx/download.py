"""Descarga de los microdatos de la ENCODAT desde el repositorio del INSP.

Uso:
    python -m drogas_mx.download                 # todo lo de ENCODAT 2025
    python -m drogas_mx.download encodat2016     # una encuesta concreta
    python -m drogas_mx.download --all           # todas las encuestas
"""

from __future__ import annotations

import argparse
import base64
import logging
import zipfile
from pathlib import Path

import requests

from drogas_mx.config import DATASETS, RAW_DIR, RemoteFile

log = logging.getLogger(__name__)

TIMEOUT_S = 300
CHUNK = 1 << 20


def form_field(remote: RemoteFile) -> str:
    """Nombre del campo del formulario que identifica al archivo en el portal."""
    encoded = base64.b64encode(remote.path.encode("utf-8")).decode("ascii")
    return f"ArchId{encoded}"


def download_file(remote: RemoteFile, dest_dir: Path, *, force: bool = False) -> Path:
    """Descarga un archivo; si es un .zip, extrae su contenido junto a él."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / remote.filename
    if dest.exists() and not force:
        log.info("Ya existe, se omite: %s", dest.name)
        return dest

    log.info("Descargando %s", remote.filename)
    with requests.post(
        remote.page_url, data={form_field(remote): ""}, stream=True, timeout=TIMEOUT_S
    ) as resp:
        resp.raise_for_status()
        if "text/html" in resp.headers.get("Content-Type", ""):
            raise RuntimeError(
                f"El portal devolvió HTML en vez de {remote.filename}; "
                "es probable que la ruta del archivo haya cambiado."
            )
        tmp = dest.with_suffix(dest.suffix + ".part")
        with tmp.open("wb") as fh:
            for chunk in resp.iter_content(CHUNK):
                fh.write(chunk)
        tmp.replace(dest)

    if dest.suffix == ".zip":
        with zipfile.ZipFile(dest) as zf:
            zf.extractall(dest_dir)
    return dest


def download_dataset(name: str, *, force: bool = False) -> list[Path]:
    files = DATASETS[name]
    return [download_file(f, RAW_DIR / name, force=force) for f in files.values()]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("datasets", nargs="*", help=f"opciones: {', '.join(DATASETS)}")
    parser.add_argument("--all", action="store_true", help="descargar todas las encuestas")
    parser.add_argument("--force", action="store_true", help="volver a descargar")
    args = parser.parse_args(argv)

    unknown = set(args.datasets) - set(DATASETS)
    if unknown:
        parser.error(f"encuesta desconocida: {', '.join(sorted(unknown))}")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    names = list(DATASETS) if args.all else (args.datasets or ["encodat2025"])
    for name in names:
        download_dataset(name, force=args.force)


if __name__ == "__main__":
    main()
