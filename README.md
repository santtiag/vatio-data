# vatio-data

Data repository for the **Intelligent Monitoring System for Electrical Parameters**. Spanish version: [README.es.md](README.es.md).

Research project in Systems Engineering at Corporación Universitaria del Caribe (CECAR). Author: Santiago José Romero Solana. Funding: MINCIENCIAS Call 938 — “Modular Technological Platform for Energy Efficiency”.

## Project

The system records electrical measurements from two blocks on the CECAR campus. The five parameters are voltage, current, active power, reactive power, and power factor.

| Block | Load | Data from |
| --- | --- | --- |
| Block A | Classrooms and academic spaces | June 2024 |
| Block F | Laboratories (main evaluation site) | November 2024 |

## Contents

| Folder | What it holds |
| --- | --- |
| `BlqA/` | Block A readings. Files `Blq6_Datos_Electricidad_1.xlsx` … `_9.xlsx`. |
| `BlqF/` | Block F readings. Files `Blq5_Datos_Electricidad_1.xlsx` … `_16.xlsx`. |
| `ClimateVariables/` | Hourly climate variables (NASA POWER): temperature, humidity, precipitation; one CSV also includes direct radiation. |

Folders are named `BlqA` / `BlqF`; the Excel files use the prefixes `Blq6` / `Blq5`.

## Electrical spreadsheet schema

Sheet `Datos`. Columns:

- `Tiempo` (Excel serial date)
- Per phase 1–3: `Voltaje_*_[V]`, `Corriente_*_[A]`, `Pot._activa_*_[W]`, `Pot._reactiva_*_[VAr]`, `Factor_de_potencia_*`
