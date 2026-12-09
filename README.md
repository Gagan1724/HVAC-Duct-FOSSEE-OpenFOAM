# HVAC Duct CFD, Fan-System Analysis and Economic Assessment

A parametric computational fluid dynamics (CFD) study of square HVAC supply ducts using OpenFOAM, followed by fan-system analysis and an engineering-based economic assessment.

## Project Overview

This project investigates the effect of square duct size on airflow characteristics, frictional pressure losses, fan energy requirements and annualized cost.

Five duct sizes were evaluated at a constant volumetric flow rate of **0.600 m³/s**:

**0.20 m · 0.25 m · 0.30 m · 0.35 m · 0.40 m**

The CFD simulations were performed using OpenFOAM's `simpleFoam` solver. A 20 m computational duct was modelled, with the downstream 5 m section used to evaluate developed-region frictional pressure loss.

The study includes:
- CFD analysis of turbulent airflow in square ducts.
- Comparison with Darcy–Weisbach and Colebrook–White engineering correlations.
- Mesh-sensitivity assessment.
- Estimation of friction-related fan power and annual energy consumption.
- Annualized economic comparison of the five duct sizes.
- An analytical fan-system pressure-loss and operating-point assessment.

## Key Results

### 1. Duct Pressure Loss and Energy

| Duct size | Pressure loss over 5 m | Estimated annual fan energy |
| :--- | :---: | :---: |
| 0.20 m | 48.50 Pa | 179.09 kWh |
| 0.25 m | 16.61 Pa | 61.32 kWh |
| 0.30 m | 6.91 Pa | 25.50 kWh |
| 0.35 m | 3.27 Pa | 12.09 kWh |
| 0.40 m | 1.71 Pa | 6.31 kWh |

The results show a reduction in frictional pressure loss as duct size increases, for the investigated flow rate.

> **Note:** Annual energy values are estimates based on 4,000 operating hours per year and an assumed fan efficiency of 65%. They represent the energy associated with the evaluated duct friction loss, not the complete HVAC system.

### 2. Economic Assessment

Among the five evaluated duct sizes, the **0.35 m** duct produced the lowest estimated annualized cost.

| Duct size | Estimated annualized cost |
| :--- | :---: |
| 0.35 m | ₹557.81 |
| 0.40 m | ₹560.16 |

The difference between these two options is small. The comparison is based on the adopted duct installation cost, electricity tariff, discount rate and evaluation period. The result should therefore be interpreted within the assumptions of this study.

### 3. Fan-System Analysis

An analytical fan-system assessment was carried out for the 0.30 m reference duct configuration.

The estimated component pressure-loss budget was approximately **182.65 Pa** at 0.600 m³/s. Manufacturer fan-performance data and engineering component-loss estimates were used to examine possible fan operating points.

This part of the work is an analytical extension of the duct CFD study, rather than a complete HVAC-system CFD simulation.

## CFD Methodology

| Parameter | Description |
| :--- | :--- |
| Software | OpenFOAM v2412 |
| Solver | `simpleFoam` |
| Flow model | Steady, incompressible turbulent RANS |
| Turbulence model | Standard $k\text{–}\varepsilon$ |
| Pressure–velocity coupling | SIMPLE |
| Mesh generation | `blockMesh` |
| Computational domain | 20 m square duct |
| Volumetric flow rate | 0.600 m³/s |
| Duct sizes | 0.20–0.40 m |
| Parallel processing | 8 MPI processes |

The numerical results were compared against established engineering correlations. The validation comparisons showed deviations of approximately **8.1–8.8%** for the tested conditions, within the selected ±10% engineering-comparison criterion. This is a correlation-based comparison, not independent experimental validation.

## Repository Structure

```text
HVAC_Duct_FOSSEE_Submission/
│
├── OpenFOAM_Cases/
│   ├── HVAC_duct_Q0p6_D0p20/
│   ├── HVAC_duct_Q0p6_D0p25/
│   ├── HVAC_duct_Q0p6_D0p30/
│   ├── HVAC_duct_Q0p6_D0p35/
│   └── HVAC_duct_Q0p6_D0p40/
│
├── Portable_Automation/
│   └── Parametric case-generation workflow
│
├── Report/
│   ├── Case study report (.pdf and .docx)
│   └── One-page abstract (.pdf and .docx)
│
├── Results/
│   └── Numerical results and CSV datasets
│
├── Figures/
│   ├── Validation plots
│   ├── Parametric study plots
│   ├── Economic assessment plots
│   └── CFD visualizations
│
├── Documentation/
│
└── Supporting_Documents/
```

## Running an OpenFOAM Case

### Requirements
- Linux or WSL Ubuntu environment
- OpenFOAM v2412
- MPI
- Bash

### Execution
First, load the OpenFOAM environment. Then navigate to the desired case directory. For example:

```bash
cd OpenFOAM_Cases/HVAC_duct_Q0p6_D0p30
```

Execute the case:

```bash
./Allrun
```

The script performs the following operations:
1. Generates the computational mesh using `blockMesh`.
2. Checks mesh quality using `checkMesh`.
3. Decomposes the case into eight parallel subdomains.
4. Runs the `simpleFoam` solver using MPI.
5. Reconstructs the final solution.
6. Samples the pressure field at the specified downstream location.

To remove generated mesh and simulation outputs from a case:

```bash
./Allclean
```

> **Important:** Back up any simulation results you wish to retain before running `Allclean`.

## Scope and Limitations
- The CFD investigation uses steady-state RANS modelling.
- The evaluated geometry consists of straight square ducts.
- The reported frictional pressure losses correspond to the downstream 5 m evaluation section.
- Annual energy and economic results depend on the stated operating and financial assumptions.
- The fan-system assessment is analytical and does not represent a complete HVAC-system CFD model.
- The economic result identifies the lowest-cost option among the five duct sizes investigated; it is not a universal duct-sizing recommendation.

## Author
**Korupolu Gagandeep**  
Department of Mechanical Engineering  
IIT (ISM) Dhanbad
