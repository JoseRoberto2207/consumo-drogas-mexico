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

## Estructura

```
├── data/
│   ├── raw/          # descargas originales (no se versionan; se regeneran con el script)
│   └── processed/    # datos limpios listos para el análisis
├── docs/
│   └── fuentes.md    # descripción de las fuentes y decisiones metodológicas
├── notebooks/        # exploración y narrativa del análisis
├── src/drogas_mx/    # código reutilizable (descarga, limpieza, estimación)
└── tests/            # pruebas con pytest
```

## Cómo reproducirlo

Requiere Python 3.11 o superior.

```bash
python -m venv .venv
source .venv/bin/activate          # en Windows: .venv\Scripts\activate
pip install -r requirements.txt -e .

python -m drogas_mx.download --all # descarga ENCODAT 2025 y 2016-2017 (~250 MB)
python -m drogas_mx.encodat2025    # calcula prevalencias -> data/processed/
python -m drogas_mx.validation     # compara contra el informe oficial -> docs/validacion.md
pytest                             # corre las pruebas
```

## Metodología

- Prevalencias ponderadas con el factor de expansión de la encuesta y errores
  estándar por **linealización de Taylor** (estratos y conglomerados), con intervalos
  de confianza al 95% en escala logit: [`src/drogas_mx/survey.py`](src/drogas_mx/survey.py).
- Indicadores construidos con las definiciones operativas del informe oficial:
  [`src/drogas_mx/encodat2025.py`](src/drogas_mx/encodat2025.py).
- **Validación:** 33 cifras del informe oficial (nacionales y por región) se
  reproducen con una diferencia máxima de 0.22 puntos porcentuales. Detalle en
  [`docs/validacion.md`](docs/validacion.md).
- Cada estimación incluye su coeficiente de variación y una etiqueta de
  confiabilidad (alta, media o baja), como en los informes del INSP. Muchas
  combinaciones de droga poco común por región tienen confiabilidad baja.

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
