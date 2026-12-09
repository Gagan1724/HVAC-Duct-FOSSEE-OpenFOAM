# Automated Parametric CFD Study of Pressure Drop and Fan Energy in HVAC Ducts

**Author:** Korupolu Gagandeep  
**Affiliation:** Department of Mechanical Engineering, IIT (ISM) Dhanbad

**Software:** OpenFOAM v2412 (`simpleFoam`), Python 3  
**Analysis:** steady incompressible RANS, standard `kEpsilon`  
**Submission status:** input-case structure and shell syntax verified; full solver execution verification pending

## Study overview

The study evaluates how square duct cross-sectional dimensions affect frictional pressure losses at a fixed volumetric flow rate of 0.600 m³/s. Five side lengths, 0.20–0.40 m, were simulated using 20 m computational domains. Approximately the first 15 m provides flow development; pressure loss is extracted over the final 5 m. This distinction applies to all reported straight-duct power, energy and economic calculations.

The numerical workflow combines OpenFOAM simulations, pressure-drop correlation comparison, selected mesh and turbulence-model investigations, and Python-based case generation and analysis. An additional **analytical fan–system extension** couples the 0.30 m CFD reference-duct friction loss with manufacturer data and estimated component resistances. The extension is not a full-system CFD simulation or physical fan test.

## Submission directory guide

| Path | Purpose |
|---|---|
| `OpenFOAM_Cases/HVAC_duct_Q0p6_D0p20/` | 0.20 m input case |
| `OpenFOAM_Cases/HVAC_duct_Q0p6_D0p25/` | 0.25 m input case |
| `OpenFOAM_Cases/HVAC_duct_Q0p6_D0p30/` | 0.30 m input case |
| `OpenFOAM_Cases/HVAC_duct_Q0p6_D0p35/` | 0.35 m input case |
| `OpenFOAM_Cases/HVAC_duct_Q0p6_D0p40/` | 0.40 m input case |
| `Documentation/` | Technical chapters and reproducibility records |
| `Results/` | Saved validation, design, economic and analytical fan-system datasets |
| `Figures/` | Plots and exported CFD visualizations |
| `Report/` | Final FOSSEE report and standalone abstract (add during assembly) |

Each supplied OpenFOAM input case contains the `0/`, `constant/` and `system/` directories together with `Allrun`, `Allclean` and `README`.

## Governing setup

Air is represented as Newtonian with density 1.2 kg/m³ and kinematic viscosity 1.50833 × 10⁻⁵ m²/s. The inlet condition imposes the bulk velocity corresponding to `Q / D²`, and the outlet uses zero-reference kinematic pressure. Walls employ no-slip velocity and turbulence wall functions. The main cases use structured hexahedral meshes and eight-process domain decomposition.

**Pressure convention:** OpenFOAM `simpleFoam` stores kinematic pressure. The downstream 5 m dimensional loss is calculated using `ΔP [Pa] = ρ [p̄(x=15 m) − p̄(x=20 m)]`, where the outlet reference is zero.

## Main results

| Square side (m) | CFD pressure loss over 5 m (Pa) | Friction-attributable annual energy (kWh/year) |
|---:|---:|---:|
| 0.20 | 48.5022 | 179.09 |
| 0.25 | 16.6065 | 61.32 |
| 0.30 | 6.9063 | 25.50 |
| 0.35 | 3.2734 | 12.09 |
| 0.40 | 1.7093 | 6.31 |

The annual energy estimates assume combined fan/motor efficiency 0.65 and 4,000 operating hours per year. They represent the incremental energy associated **only with the developed 5 m straight-duct friction**.

The annualized cost screening found the lowest calculated total among the five candidate sizes at **0.35 m** (₹557.81/year), only ₹2.34/year below the 0.40 m case, under the adopted baseline assumptions. These are **illustrative**, not site-specific quotations or a universal economic optimum.

For the separate conceptual full HVAC system, the 0.30 m reference case was combined with assumed filter, coil, connection, elbow and discharge losses. The resulting modeled resistance was 182.646 Pa at 0.600 m³/s. An intermediate fan-control signal near 8.4 V was estimated analytically. Actual installation effects and controller calibration remain unverified.

## Reproducibility

1. Activate the **OpenFOAM v2412** environment on a compatible system and inspect the case-specific `README`.
2. Execute `./Allrun` **only in an intentionally selected, disposable case copy** after confirming computational resources. The script generates a mesh, runs `checkMesh`, decomposes into eight MPI subdomains, runs `simpleFoam`, reconstructs the solution and extracts pressure.
3. `./Allclean` deletes generated mesh/results in the case where it is executed. It **must never be run in the original completed project directory**. Check the current directory and the case copy before using it.
4. For immediate review, use the archived results under `Results/` rather than rerunning the simulations. The five input cases have passed structural and shell-syntax checks, but full from-scratch run/cleanup verification remains pending.

## Technical provenance and scope

Validation comparisons are against a smooth Colebrook/Darcy–Weisbach engineering reference for a square duct, not independent flow-field experiments. The 8 m/s final pressure sample was recovered from its retained post-processing log. Selected mesh-sensitivity values require final source-log reconciliation.

The fan–system model combines catalog data and ASHRAE-style fitting correlations for a proposed arrangement. Catalog interpolation, assumed flow scaling, fan total-pressure conversion, mismatched coil thermal conditions, and unquantified outlet system effects limit its design certainty. Detailed calculation files and source records should remain with the final archive.

**Before submission:** complete figure and reference checks, include the original 8 m/s pressure-sampling log, run reproducibility tests in a disposable copy with explicit permission, prepare a single compliant archive, and complete the required originality screening.
