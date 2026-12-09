# Automation Input Equivalence Audit

Five generated parametric cases were compared with the packaged reference cases.

Numerical tolerance: relative 1e-5, absolute 1e-9.

| Duct | Input file | Comparison |
|---|---|---|
| 0p20 | `0/U` | EXACT |
| 0p20 | `0/p` | EXACT |
| 0p20 | `0/k` | EXACT |
| 0p20 | `0/epsilon` | EQUIVALENT WITHIN TOLERANCE |
| 0p20 | `0/nut` | EXACT |
| 0p20 | `constant/transportProperties` | EXACT |
| 0p20 | `constant/turbulenceProperties` | EXACT |
| 0p20 | `system/blockMeshDict` | EQUIVALENT WITHIN TOLERANCE |
| 0p20 | `system/controlDict` | EXACT |
| 0p20 | `system/fvSchemes` | EXACT |
| 0p20 | `system/fvSolution` | EXACT |
| 0p20 | `system/decomposeParDict` | EXACT |
| 0p20 | `system/pAvg_x15` | EXACT |
| 0p25 | `0/U` | EXACT |
| 0p25 | `0/p` | EXACT |
| 0p25 | `0/k` | EXACT |
| 0p25 | `0/epsilon` | EQUIVALENT WITHIN TOLERANCE |
| 0p25 | `0/nut` | EXACT |
| 0p25 | `constant/transportProperties` | EXACT |
| 0p25 | `constant/turbulenceProperties` | EXACT |
| 0p25 | `system/blockMeshDict` | EXACT |
| 0p25 | `system/controlDict` | EXACT |
| 0p25 | `system/fvSchemes` | EXACT |
| 0p25 | `system/fvSolution` | EXACT |
| 0p25 | `system/decomposeParDict` | EXACT |
| 0p25 | `system/pAvg_x15` | EXACT |
| 0p30 | `0/U` | EQUIVALENT WITHIN TOLERANCE |
| 0p30 | `0/p` | EXACT |
| 0p30 | `0/k` | EQUIVALENT WITHIN TOLERANCE |
| 0p30 | `0/epsilon` | EQUIVALENT WITHIN TOLERANCE |
| 0p30 | `0/nut` | EXACT |
| 0p30 | `constant/transportProperties` | EXACT |
| 0p30 | `constant/turbulenceProperties` | EXACT |
| 0p30 | `system/blockMeshDict` | EXACT |
| 0p30 | `system/controlDict` | EXACT |
| 0p30 | `system/fvSchemes` | EXACT |
| 0p30 | `system/fvSolution` | EXACT |
| 0p30 | `system/decomposeParDict` | EXACT |
| 0p30 | `system/pAvg_x15` | EXACT |
| 0p35 | `0/U` | EXACT |
| 0p35 | `0/p` | EXACT |
| 0p35 | `0/k` | EQUIVALENT WITHIN TOLERANCE |
| 0p35 | `0/epsilon` | EQUIVALENT WITHIN TOLERANCE |
| 0p35 | `0/nut` | EXACT |
| 0p35 | `constant/transportProperties` | EXACT |
| 0p35 | `constant/turbulenceProperties` | EXACT |
| 0p35 | `system/blockMeshDict` | EXACT |
| 0p35 | `system/controlDict` | EXACT |
| 0p35 | `system/fvSchemes` | EXACT |
| 0p35 | `system/fvSolution` | EXACT |
| 0p35 | `system/decomposeParDict` | EXACT |
| 0p35 | `system/pAvg_x15` | EXACT |
| 0p40 | `0/U` | EQUIVALENT WITHIN TOLERANCE |
| 0p40 | `0/p` | EXACT |
| 0p40 | `0/k` | EXACT |
| 0p40 | `0/epsilon` | EQUIVALENT WITHIN TOLERANCE |
| 0p40 | `0/nut` | EXACT |
| 0p40 | `constant/transportProperties` | EXACT |
| 0p40 | `constant/turbulenceProperties` | EXACT |
| 0p40 | `system/blockMeshDict` | EQUIVALENT WITHIN TOLERANCE |
| 0p40 | `system/controlDict` | EXACT |
| 0p40 | `system/fvSchemes` | EXACT |
| 0p40 | `system/fvSolution` | EXACT |
| 0p40 | `system/decomposeParDict` | EXACT |
| 0p40 | `system/pAvg_x15` | EXACT |

This is a static input comparison. It does not establish solver-output reproducibility.
