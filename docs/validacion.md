# Validación contra el informe oficial de la ENCODAT

Generado con `python -m drogas_mx.validation`. Cifras en porcentaje de la
población de 12 a 65 años. La referencia son los cuadros 1.1, 1.2, 1.5 y 1.7
del informe completo de la ENCODAT 2025 (INSP, diciembre de 2025), que trae
2016 y 2025 con la misma definición de regiones y redondea a un decimal.

## ENCODAT 2016

- Indicadores comparados: **33**
- Diferencia absoluta máxima: **0.13 pp**
- Diferencia absoluta promedio: **0.03 pp**

| Cuadro | Sustancia | Periodo | Dominio | Oficial | IC oficial | Nuestro | IC nuestro | Dif. (pp) |
|---|---|---|---|---:|---|---:|---|---:|
| 1.1 | Cualquier droga ilegal | alguna vez | Nacional | 9.9 | 9.4-10.4 | 9.92 | 9.4-10.4 | +0.02 |
| 1.1 | Cualquier droga ilegal | último año | Nacional | 2.7 | 2.4-2.9 | 2.68 | 2.4-2.9 | -0.02 |
| 1.2 | Cannabis | alguna vez | Nacional | 8.6 | 8.2-9.1 | 8.69 | 8.2-9.2 | +0.09 |
| 1.2 | Cocaína (incluye crack) | alguna vez | Nacional | 3.5 | 3.2-3.8 | 3.54 | 3.3-3.8 | +0.04 |
| 1.2 | Crack | alguna vez | Nacional | 0.9 | 0.7-1.0 | 0.87 | 0.7-1.0 | -0.03 |
| 1.2 | Alucinógenos | alguna vez | Nacional | 0.7 | 0.6-0.8 | 0.69 | 0.6-0.8 | -0.01 |
| 1.2 | Inhalables | alguna vez | Nacional | 1.1 | 1.0-1.3 | 1.12 | 1.0-1.3 | +0.02 |
| 1.2 | Heroína | alguna vez | Nacional | 0.2 | 0.1-0.3 | 0.17 | 0.1-0.3 | -0.03 |
| 1.2 | Estimulantes tipo anfetamínico | alguna vez | Nacional | 0.9 | 0.7-1.0 | 0.88 | 0.8-1.0 | -0.02 |
| 1.2 | Cannabis | último año | Nacional | 2.1 | 1.9-2.4 | 2.14 | 1.9-2.4 | +0.04 |
| 1.2 | Cocaína (incluye crack) | último año | Nacional | 0.8 | 0.6-1.0 | 0.80 | 0.6-1.0 | +0.00 |
| 1.2 | Crack | último año | Nacional | 0.2 | 0.1-0.3 | 0.18 | 0.1-0.3 | -0.02 |
| 1.2 | Alucinógenos | último año | Nacional | 0.2 | 0.1-0.3 | 0.16 | 0.1-0.3 | -0.04 |
| 1.2 | Inhalables | último año | Nacional | 0.2 | 0.2-0.3 | 0.25 | 0.2-0.3 | +0.05 |
| 1.2 | Estimulantes tipo anfetamínico | último año | Nacional | 0.2 | 0.2-0.3 | 0.24 | 0.2-0.3 | +0.04 |
| 1.5 | Cualquier droga ilegal | alguna vez | Península Norte | 11.9 | 10.6-13.4 | 11.93 | 10.6-13.4 | +0.03 |
| 1.5 | Cualquier droga ilegal | alguna vez | Noroccidental | 10.4 | 9.3-11.7 | 10.43 | 9.3-11.7 | +0.03 |
| 1.5 | Cualquier droga ilegal | alguna vez | Norcentral | 10.7 | 9.0-12.6 | 10.78 | 9.1-12.7 | +0.08 |
| 1.5 | Cualquier droga ilegal | alguna vez | Nororiental | 8.9 | 7.8-10.1 | 8.91 | 7.8-10.1 | +0.01 |
| 1.5 | Cualquier droga ilegal | alguna vez | Occidental | 13.7 | 11.7-16.0 | 13.83 | 11.8-16.1 | +0.13 |
| 1.5 | Cualquier droga ilegal | alguna vez | Ciudad de México | 10.3 | 8.2-12.8 | 10.28 | 8.2-12.8 | -0.02 |
| 1.5 | Cualquier droga ilegal | alguna vez | Centro | 9.1 | 8.1-10.2 | 9.11 | 8.1-10.2 | +0.01 |
| 1.5 | Cualquier droga ilegal | alguna vez | Centro Sur | 8.1 | 7.2-9.0 | 8.07 | 7.2-9.1 | -0.03 |
| 1.5 | Cualquier droga ilegal | alguna vez | Sur | 9.3 | 8.4-10.4 | 9.34 | 8.4-10.4 | +0.04 |
| 1.7 | Cualquier droga ilegal | último año | Península Norte | 3.7 | 3.0-4.6 | 3.71 | 3.0-4.6 | +0.01 |
| 1.7 | Cualquier droga ilegal | último año | Noroccidental | 3.1 | 2.5-3.8 | 3.08 | 2.5-3.8 | -0.02 |
| 1.7 | Cualquier droga ilegal | último año | Norcentral | 3.1 | 2.3-4.2 | 3.07 | 2.3-4.2 | -0.03 |
| 1.7 | Cualquier droga ilegal | último año | Nororiental | 2.0 | 1.5-2.6 | 2.00 | 1.5-2.6 | -0.00 |
| 1.7 | Cualquier droga ilegal | último año | Occidental | 4.1 | 3.0-5.6 | 4.15 | 3.1-5.6 | +0.05 |
| 1.7 | Cualquier droga ilegal | último año | Ciudad de México | 2.7 | 1.8-4.1 | 2.74 | 1.8-4.1 | +0.04 |
| 1.7 | Cualquier droga ilegal | último año | Centro | 2.4 | 2.0-2.9 | 2.42 | 2.0-2.9 | +0.02 |
| 1.7 | Cualquier droga ilegal | último año | Centro Sur | 2.1 | 1.7-2.7 | 2.14 | 1.7-2.7 | +0.04 |
| 1.7 | Cualquier droga ilegal | último año | Sur | 2.0 | 1.6-2.5 | 1.97 | 1.6-2.5 | -0.03 |

## ENCODAT 2025

- Indicadores comparados: **33**
- Diferencia absoluta máxima: **0.22 pp**
- Diferencia absoluta promedio: **0.06 pp**

| Cuadro | Sustancia | Periodo | Dominio | Oficial | IC oficial | Nuestro | IC nuestro | Dif. (pp) |
|---|---|---|---|---:|---|---:|---|---:|
| 1.1 | Cualquier droga ilegal | alguna vez | Nacional | 13.1 | 12.3-14.0 | 13.14 | 12.3-14.1 | +0.04 |
| 1.1 | Cualquier droga ilegal | último año | Nacional | 2.9 | 2.5-3.3 | 2.80 | 2.4-3.2 | -0.10 |
| 1.2 | Cannabis | alguna vez | Nacional | 12.0 | 11.1-12.8 | 11.99 | 11.2-12.9 | -0.01 |
| 1.2 | Cocaína (incluye crack) | alguna vez | Nacional | 3.6 | 3.2-4.0 | 3.57 | 3.2-4.0 | -0.03 |
| 1.2 | Crack | alguna vez | Nacional | 0.9 | 0.7-1.2 | 0.93 | 0.7-1.2 | +0.03 |
| 1.2 | Alucinógenos | alguna vez | Nacional | 1.3 | 1.1-1.7 | 1.35 | 1.1-1.7 | +0.05 |
| 1.2 | Inhalables | alguna vez | Nacional | 1.0 | 0.8-1.4 | 1.07 | 0.8-1.4 | +0.07 |
| 1.2 | Heroína | alguna vez | Nacional | 0.1 | 0.1-0.2 | 0.14 | 0.1-0.2 | +0.04 |
| 1.2 | Estimulantes tipo anfetamínico | alguna vez | Nacional | 1.5 | 1.2-1.8 | 1.49 | 1.2-1.8 | -0.01 |
| 1.2 | Cannabis | último año | Nacional | 2.5 | 2.1-2.9 | 2.38 | 2.0-2.8 | -0.12 |
| 1.2 | Cocaína (incluye crack) | último año | Nacional | 0.5 | 0.4-0.7 | 0.50 | 0.4-0.7 | +0.00 |
| 1.2 | Crack | último año | Nacional | 0.2 | 0.1-0.3 | 0.16 | 0.1-0.3 | -0.04 |
| 1.2 | Alucinógenos | último año | Nacional | 0.2 | 0.1-0.3 | 0.19 | 0.1-0.3 | -0.01 |
| 1.2 | Inhalables | último año | Nacional | 0.1 | 0.1-0.2 | 0.12 | 0.1-0.2 | +0.02 |
| 1.2 | Estimulantes tipo anfetamínico | último año | Nacional | 0.3 | 0.2-0.4 | 0.28 | 0.2-0.4 | -0.02 |
| 1.5 | Cualquier droga ilegal | alguna vez | Península Norte | 19.5 | 17.5-21.6 | 19.65 | 17.6-21.8 | +0.15 |
| 1.5 | Cualquier droga ilegal | alguna vez | Noroccidental | 16.9 | 15.0-18.9 | 16.94 | 15.0-19.0 | +0.04 |
| 1.5 | Cualquier droga ilegal | alguna vez | Norcentral | 13.8 | 12.1-15.7 | 13.99 | 12.2-16.0 | +0.19 |
| 1.5 | Cualquier droga ilegal | alguna vez | Nororiental | 12.2 | 10.6-14.1 | 12.24 | 10.5-14.2 | +0.04 |
| 1.5 | Cualquier droga ilegal | alguna vez | Occidental | 13.6 | 11.6-15.8 | 13.38 | 11.5-15.5 | -0.22 |
| 1.5 | Cualquier droga ilegal | alguna vez | Ciudad de México | 18.0 | 15.9-20.3 | 18.20 | 16.1-20.5 | +0.20 |
| 1.5 | Cualquier droga ilegal | alguna vez | Centro | 14.1 | 12.0-16.6 | 14.15 | 12.0-16.7 | +0.05 |
| 1.5 | Cualquier droga ilegal | alguna vez | Centro Sur | 7.5 | 6.1-9.1 | 7.48 | 6.1-9.2 | -0.02 |
| 1.5 | Cualquier droga ilegal | alguna vez | Sur | 9.0 | 7.2-11.2 | 8.96 | 7.1-11.2 | -0.04 |
| 1.7 | Cualquier droga ilegal | último año | Península Norte | 4.5 | 3.5-5.7 | 4.50 | 3.5-5.7 | +0.00 |
| 1.7 | Cualquier droga ilegal | último año | Noroccidental | 4.0 | 3.1-5.2 | 3.88 | 3.0-5.1 | -0.12 |
| 1.7 | Cualquier droga ilegal | último año | Norcentral | 3.5 | 2.6-4.6 | 3.46 | 2.6-4.6 | -0.04 |
| 1.7 | Cualquier droga ilegal | último año | Nororiental | 2.2 | 1.5-3.0 | 2.14 | 1.5-3.0 | -0.06 |
| 1.7 | Cualquier droga ilegal | último año | Occidental | 3.2 | 2.4-4.4 | 3.18 | 2.4-4.3 | -0.02 |
| 1.7 | Cualquier droga ilegal | último año | Ciudad de México | 3.2 | 2.4-4.3 | 3.27 | 2.5-4.3 | +0.07 |
| 1.7 | Cualquier droga ilegal | último año | Centro | 3.3 | 2.4-4.5 | 3.15 | 2.3-4.4 | -0.15 |
| 1.7 | Cualquier droga ilegal | último año | Centro Sur | 1.4 | 1.0-2.1 | 1.31 | 0.8-2.0 | -0.09 |
| 1.7 | Cualquier droga ilegal | último año | Sur | 1.7 | 1.0-2.8 | 1.64 | 1.0-2.6 | -0.06 |

## Por qué no coinciden al 100%

El INSP revisó a mano las respuestas abiertas (nombres de sustancias) y
reclasificó algunos casos; esa corrección no viene en la base pública. La
aproximamos excluyendo a quienes solo usaron la sustancia untada o "no como
droga". Las drogas médicas no se validan todavía: su revisión manual descartó
medicamentos no psicoactivos (paracetamol, ibuprofeno…) que requieren una
clasificación propia.
