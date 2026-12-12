# Consumo de drogas en México por región

Análisis de datos sobre el consumo de drogas en las distintas regiones de México,
con los microdatos públicos de la **Encuesta Nacional de Consumo de Drogas, Alcohol
y Tabaco (ENCODAT)** 2025 y 2016-2017.

> 🚧 Proyecto en desarrollo.

## Preguntas que busca responder

1. ¿Qué drogas se consumen más en cada región del país?
2. ¿Cómo varía el consumo por edad y sexo dentro de cada región?
3. ¿Cómo cambió el consumo entre 2016 y 2025?
4. ¿A qué edad se empieza a consumir y cómo difiere entre regiones?

## Tablero interactivo

[`tablero/index.html`](tablero/index.html) es una sola página autocontenida: se abre
con doble clic en cualquier navegador, sin servidor ni conexión. Incluye un mapa de
mosaicos por estado (coloreado por región), la gráfica de cambio 2016-2025 con
intervalos de confianza y la tabla completa, con filtros por sustancia, periodo y año.

## Estructura

```
├── data/
│   ├── raw/          # descargas originales (no se versionan; se regeneran con el script)
│   └── processed/    # datos limpios listos para el análisis
├── docs/
│   └── fuentes.md    # descripción de las fuentes y decisiones metodológicas
├── notebooks/        # exploración y narrativa del análisis
├── src/drogas_mx/    # código reutilizable (descarga, limpieza, estimación, tablero)
├── tablero/          # tablero interactivo generado (index.html)
└── tests/            # pruebas con pytest
```

## Cómo reproducirlo

Requiere Python 3.11 o superior.

```bash
python -m venv .venv
source .venv/bin/activate          # en Windows: .venv\Scripts\activate
pip install -r requirements.txt -e .

python -m drogas_mx.download --all # descarga ENCODAT 2025 y 2016-2017 (~250 MB)
python -m drogas_mx.comparacion    # prevalencias 2016 y 2025 + cambios -> data/processed/
python -m drogas_mx.validation     # compara contra el informe oficial -> docs/validacion.md
python -m drogas_mx.tablero        # genera el tablero interactivo -> tablero/index.html
pytest                             # corre las pruebas
```

## Metodología

- Prevalencias ponderadas con el factor de expansión de la encuesta y errores
  estándar por **linealización de Taylor** (estratos y conglomerados), con intervalos
  de confianza al 95% en escala logit: [`src/drogas_mx/survey.py`](src/drogas_mx/survey.py).
- Indicadores construidos con las definiciones operativas del informe oficial:
  [`src/drogas_mx/encodat2025.py`](src/drogas_mx/encodat2025.py).
- **Validación:** 66 cifras del informe oficial (33 de 2016 y 33 de 2025, nacionales
  y por región) se reproducen con una diferencia máxima de 0.22 puntos porcentuales.
  Detalle en [`docs/validacion.md`](docs/validacion.md).
- **Cambio 2016-2025:** diferencia de prevalencias con IC al 95% y dos criterios de
  significancia, la prueba z y el traslape de intervalos que usa el INSP:
  [`src/drogas_mx/comparacion.py`](src/drogas_mx/comparacion.py).
- Cada estimación incluye su coeficiente de variación y una etiqueta de
  confiabilidad (alta, media o baja), como en los informes del INSP. Muchas
  combinaciones de droga poco común por región tienen confiabilidad baja.

## Hallazgos preliminares

Consumo de cualquier droga ilegal **alguna vez en la vida**, población de 12 a 65 años:

| Región | 2016 | 2025 | Cambio |
|---|---:|---:|---|
| Nacional | 9.9% | 13.1% | ▲ +3.2 pp |
| Ciudad de México | 10.3% | 18.2% | ▲ +7.9 pp |
| Península Norte (BC, BCS, Son.) | 11.9% | 19.7% | ▲ +7.7 pp |
| Noroccidental (Chih., Dgo.)* | 10.4% | 16.9% | ▲ +6.5 pp |
| Centro | 9.1% | 14.2% | ▲ +5.0 pp |
| Nororiental (SLP, Tamps.) | 8.9% | 12.2% | ▲ +3.3 pp |
| Norcentral (Coah., NL) | 10.8% | 14.0% | ▲ +3.2 pp** |
| Occidental | 13.8% | 13.4% | sin cambio |
| Sur | 9.3% | 9.0% | sin cambio |
| Centro Sur (Gro., Mich., Oax., Ver.) | 8.1% | 7.5% | sin cambio |

\* En 2016 incluye Sinaloa. \*\* Significativo con prueba z (p = 0.02), no con el criterio de traslape de IC del INSP.

Más gente ha probado alguna droga, pero el **consumo en el último año no cambió de
forma significativa** a nivel nacional (2.7% → 2.8%). La brecha entre el norte y la
capital frente al sur del país se amplió.

## Fuentes

Detalle completo en [`docs/fuentes.md`](docs/fuentes.md).

- Instituto Nacional de Salud Pública (INSP), CONASAMA e INPRF. *Encuesta Nacional de
  Consumo de Drogas, Alcohol y Tabaco 2025*. https://encuestas.insp.mx/repositorio/encuestas/ENCODAT2025/
- INSP, CONADIC e INPRF. *ENCODAT 2016-2017*. https://encuestas.insp.mx/repositorio/encuestas/ENCODAT2016/

## Consideraciones

- Las encuestas de consumo de drogas tienden a **subestimar** el consumo real, porque
  algunas personas no lo reportan.
- La muestra de la ENCODAT está diseñada para dar resultados **por región**. Las
  cifras por estado no son confiables.
- Todos los datos son agregados y anónimos. El proyecto no identifica a ninguna persona.
