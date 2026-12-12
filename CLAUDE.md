# Notas para Claude

- Idioma del proyecto: español (código con nombres en español o inglés, docs en español).
- El usuario es desarrollador .NET senior con Python intermedio: código tipado, modular, con pruebas.
- Paquete en `src/drogas_mx/`; pruebas con `pytest` (`pythonpath = src` en pyproject).
- `data/raw/` no se versiona: se regenera con `python -m drogas_mx.download --all`.
- Unidad de análisis principal: las 9 regiones de la ENCODAT 2025 (`config.REGIONES_2025`).
  Las estimaciones por estado no son confiables (muestras pequeñas).
- Estimar siempre con el factor de expansión (`ponde_f` en 2025, `ponde_ss` en 2016)
  y considerar el diseño muestral (`estrato`, `mi_upm`) para los errores estándar.
- Fuentes y hallazgos de calidad de datos: `docs/fuentes.md`.
- Trabajar en ramas `claude/...`; `main` se actualiza vía Pull Request.
- Pipeline: `download` -> `comparacion` (prevalencias 2016 y 2025 + cambios) -> `validation`.
  Cada encuesta (`encodat2016.py`, `encodat2025.py`) entrega columnas estándar
  (`peso`, `estrato_var`, `upm`, `region`) e indicadores `"<sustancia> | <periodo>"`;
  `prevalencias.tabla_por_region` hace el resto.
  Cualquier cambio en indicadores debe mantener `pytest` en verde (incluye la validación).
- Tablero: `python -m drogas_mx.tablero` llena `src/drogas_mx/templates/tablero.html`
  con los CSV de `data/processed` -> `tablero/index.html`. Publicado como artifact
  privado (slug ce0d0e69-7851-4546-b6ef-6ed55bc8a3c4); al regenerarlo, republicar ese mismo.
