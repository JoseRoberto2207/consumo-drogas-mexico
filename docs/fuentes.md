# Fuentes de datos

Revisión hecha en diciembre de 2026. Las cifras de tamaño y cobertura se
verificaron con los microdatos descargados.

## 1. ENCODAT 2025 (fuente principal)

**Encuesta Nacional de Consumo de Drogas, Alcohol y Tabaco 2025**, levantada por el
INSP junto con la CONASAMA y el INPRF.

- Portal: https://encuestas.insp.mx/repositorio/encuestas/ENCODAT2025/
- Microdatos públicos en CSV, SPSS y Stata, con catálogo de variables (xlsx) y cuestionarios (pdf).
- Descarga automatizada: `python -m drogas_mx.download encodat2025`

**Cuestionario individual (adolescentes y adultos)**

| Dato | Valor |
|---|---|
| Registros | 19,200 personas |
| Variables | 937 |
| Edad | 12 a 65 años |
| Factor de expansión | `ponde_f` |
| Diseño muestral | `estrato` (3 niveles), `mi_upm` (unidades primarias de muestreo) |
| Geografía | `region` (9 regiones), `entidad` / `desc_ent` |

**Regiones (catálogo oficial, variable `region`)**

| # | Región | Entidades |
|---|---|---|
| 1 | Península Norte | Baja California, Baja California Sur, Sonora |
| 2 | Noroccidental | Chihuahua, Durango |
| 3 | Norcentral | Coahuila, Nuevo León |
| 4 | Nororiental | San Luis Potosí, Tamaulipas |
| 5 | Occidental | Aguascalientes, Colima, Jalisco, Nayarit, Zacatecas |
| 6 | Ciudad de México | Ciudad de México |
| 7 | Centro | Guanajuato, Hidalgo, Edo. de México, Morelos, Puebla, Querétaro, Tlaxcala |
| 8 | Centro Sur | Guerrero, Michoacán, Oaxaca, Veracruz |
| 9 | Sur | Campeche, Chiapas, Quintana Roo, Tabasco, Yucatán |

**Hallazgos importantes para el análisis**

- **Sinaloa (25) no aparece** en la base individual 2025. Hay que explicarlo en el análisis.
- **La muestra está diseñada para estimar por región, no por estado.** Cada región
  tiene unos 1,900 a 2,500 casos, pero algunos estados tienen apenas 76. Las cifras por
  estado tendrían márgenes de error enormes, así que la unidad de análisis principal será la **región**.
- Para estimar bien hay que usar el **factor de expansión** y el **diseño muestral**
  (estratos y UPM) al calcular intervalos de confianza, no solo promedios simples.

**Sustancias que cubre (sección DI, entre otras):** mariguana, cocaína, crack,
alucinógenos, inhalables, heroína, fentanilo, estimulantes tipo metanfetamina
(cristal, éxtasis), además de medicamentos fuera de prescripción (sección DM), alcohol (AL) y tabaco (TB).

## 2. ENCODAT 2016-2017 (comparación en el tiempo)

- Portal: https://encuestas.insp.mx/repositorio/encuestas/ENCODAT2016/
- Descarga: `python -m drogas_mx.download encodat2016`
- 56,877 registros. El CSV está **separado por `;`**.
- Factor de expansión: `ponde_ss`. **No trae variable de región**, pero sí `entidad`,
  así que se puede reconstruir la región para comparar con 2025.
- Ojo: la definición de regiones y algunas preguntas cambiaron entre ediciones. Las
  comparaciones deben limitarse a indicadores equivalentes (por ejemplo, "consumo
  alguna vez en la vida" de cada droga).

## 3. Fuentes complementarias (por evaluar)

- **Informe y resumen ejecutivo ENCODAT 2025** (INSP/gob.mx): sirven para **validar**
  nuestras estimaciones contra las cifras oficiales.
- **SISVEA**: personas que llegan a centros de tratamiento, por estado. Hay reportes
  anuales en PDF, pero no encontramos todavía una base de datos abierta.
- **ENCODE** (estudiantes): pendiente de revisar disponibilidad.

## Red del entorno de trabajo

El entorno en la nube del proyecto permite `encuestas.insp.mx` y `www.gob.mx`. Si se
agrega una fuente nueva de otro sitio, hay que habilitarlo en el entorno.
