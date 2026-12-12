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

**Decisiones para replicar los indicadores oficiales**

- Las definiciones vienen del *Cuadro Suplementario 1* del informe completo.
- El INSP revisó a mano las respuestas abiertas y reclasificó casos, algo que no está
  en la base pública. Se aproxima excluyendo a quien **solo** usó la sustancia
  "untada o frotada" o "no como droga" (pregunta DI3). Así se eliminan casos como
  el *mariguanol* y las pomadas. Sin esta regla, el cannabis daba 12.8% (oficial: 12.0%).
- "Cocaína" en los cuadros oficiales incluye crack.
- Fentanilo: el indicador oficial de "cualquier droga ilegal alguna vez" no lo
  incluye, pero el de "último año" sí. Se replica igual.
- **Drogas médicas: pendiente.** Sin la revisión manual salen en 3.4% contra 2.5% oficial,
  porque se cuelan medicamentos no psicoactivos (paracetamol, ibuprofeno, melatonina).
  Requiere clasificar los nombres de medicamentos.
- Estratos de varianza: región × estrato. Los IC nacionales coinciden con los oficiales.

## 2. ENCODAT 2016-2017 (comparación en el tiempo)

- Portal: https://encuestas.insp.mx/repositorio/encuestas/ENCODAT2016/
- Descarga: `python -m drogas_mx.download encodat2016` (base individual + base de hogares)
- 56,877 registros, 12 a 65 años. Factor de expansión: `ponde_ss` (suma 85.3 millones).

**Particularidades que se resolvieron (ver `encodat2016.py`)**

- CSV separado por `;`, con BOM y decimales con coma.
- **El diseño muestral no está en la base individual**: `est_var` (estratos) y
  `code_upm` (UPM) vienen en la base de hogares. Se unen con `id_hogar` = `id_pers`
  sin los dos últimos caracteres (100% de coincidencia).
- Las preguntas de drogas vienen en **dos bloques** (`di1a` y `di1a2`, etc.). Cuenta
  como consumo un Sí en cualquiera de los dos.
- Códigos del modo de uso distintos a 2025: **6 = untada, 7 = no como droga**.
- **Último año:** `di6` es Sí/No y **no se le pregunta a quien empezó a consumir en
  los últimos 12 meses** (`di5_1` = Sí). Si no se les cuenta, la prevalencia sale a la
  mitad (1.2% contra 2.7% oficial). En 2025 no hay este salto.
- No hay variable de región: se construye desde la entidad con la definición 2025.
- No existen las preguntas de fentanilo (no se puede comparar).

**Validación:** 33 cifras de 2016 del informe 2025 se reproducen con una diferencia
máxima de 0.13 pp, incluidos los intervalos de confianza.

### Sinaloa

**Sinaloa no se encuestó en 2025** por la inseguridad en el estado, para proteger a
los equipos de campo, y su muestra se redistribuyó entre Chihuahua y Durango (nota
del Cuadro Suplementario del informe). Para las cifras de 2016, el INSP lo deja en la
región **Noroccidental**, y así se replica. Por eso la comparación 2016-2025 de esa
región no cubre exactamente el mismo territorio; la tabla de comparación lo anota.

### Criterio de significancia

El informe da por significativo un cambio solo si los IC al 95% **no se traslapan**,
un criterio conservador. El proyecto reporta ese criterio (`tendencia_inst`) y además
una prueba z de la diferencia (`tendencia`), que es el estándar. Coinciden en la
mayoría de los casos. Las diferencias están en cambios moderados (por ejemplo, el
aumento en Norcentral, p = 0.02, que el criterio de traslape no detecta) y en
estimaciones con confiabilidad baja. Cuando un año no tiene casos en la muestra, el
cambio se marca como "no evaluable".

## 3. Fuentes complementarias (por evaluar)

- **Informe y resumen ejecutivo ENCODAT 2025** (INSP/gob.mx): sirven para **validar**
  nuestras estimaciones contra las cifras oficiales.
- **SISVEA**: personas que llegan a centros de tratamiento, por estado. Hay reportes
  anuales en PDF, pero no encontramos todavía una base de datos abierta.
- **ENCODE** (estudiantes): pendiente de revisar disponibilidad.

## Red del entorno de trabajo

El entorno en la nube del proyecto permite `encuestas.insp.mx` y `www.gob.mx`. Si se
agrega una fuente nueva de otro sitio, hay que habilitarlo en el entorno.
