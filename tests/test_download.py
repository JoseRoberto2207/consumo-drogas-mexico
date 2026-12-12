import base64

from drogas_mx.config import DATASETS, REGIONES_2025, RemoteFile
from drogas_mx.download import form_field


def test_form_field_codifica_la_ruta_en_base64():
    remote = RemoteFile("ENCODAT2025", "carpeta/archivo.csv.zip")
    field = form_field(remote)
    assert field.startswith("ArchId")
    assert base64.b64decode(field[len("ArchId"):]).decode() == "carpeta/archivo.csv.zip"


def test_form_field_coincide_con_el_portal_para_rutas_con_acentos():
    # Valor copiado de la página de descargas de ENCODAT 2025.
    esperado = (
        "ArchIdQmFzZXMgZGUgZGF0b3MgZGUgRU5DT0RBVCAyMDI1LzAyLUN1ZXN0aW9uYXJpbyBp"
        "bmRpdmlkdWFsL0VOQ09EQVRfMjAyNV9BRE9MRVNDRU5URVNfQURVTFRPUy5jc3YuY3N2LnppcA=="
    )
    assert form_field(DATASETS["encodat2025"]["individual_csv"]) == esperado


def test_cada_archivo_apunta_a_la_pagina_de_su_encuesta():
    for files in DATASETS.values():
        for remote in files.values():
            assert remote.page_url.endswith(f"/{remote.survey}/descargas.php")


def test_hay_nueve_regiones():
    assert sorted(REGIONES_2025) == list(range(1, 10))
