# vatio-data

Repositorio de datos del **Sistema Inteligente de Monitoreo de Parámetros Eléctricos**. Versión en inglés: [README.md](README.md).

Proyecto de investigación de Ingeniería de Sistemas, Corporación Universitaria del Caribe (CECAR). Autor: Santiago José Romero Solana. Financiamiento: Convocatoria 938 de MINCIENCIAS — «Plataforma Tecnológica Modular de Eficiencia Energética».

## Proyecto

El sistema registra mediciones eléctricas de dos bloques del campus CECAR. Los cinco parámetros son voltaje, corriente, potencia activa, potencia reactiva y factor de potencia.

| Bloque | Carga | Datos desde |
| --- | --- | --- |
| Bloque A | Aulas y espacios académicos | junio 2024 |
| Bloque F | Laboratorios (punto de evaluación principal) | noviembre 2024 |

## Contenido

| Carpeta | Qué hay |
| --- | --- |
| `BlqA/` | Lecturas del Bloque A. Archivos `Blq6_Datos_Electricidad_1.xlsx` … `_9.xlsx`. |
| `BlqF/` | Lecturas del Bloque F. Archivos `Blq5_Datos_Electricidad_1.xlsx` … `_16.xlsx`. |
| `ClimateVariables/` | Variables climáticas horarias (NASA POWER): temperatura, humedad, precipitación; un CSV incluye también radiación directa. |

Las carpetas se llaman `BlqA` / `BlqF`; los Excel usan el prefijo `Blq6` / `Blq5`.

## Esquema de los Excel eléctricos

Hoja `Datos`. Columnas:

- `Tiempo` (serial de Excel)
- Por fase 1–3: `Voltaje_*_[V]`, `Corriente_*_[A]`, `Pot._activa_*_[W]`, `Pot._reactiva_*_[VAr]`, `Factor_de_potencia_*`

## Uso

Datos de investigación; no es un feed en tiempo real. El portafolio del proyecto está en `~/projects/vatio_project` (sitio ilustrativo; no expone lecturas operacionales).
