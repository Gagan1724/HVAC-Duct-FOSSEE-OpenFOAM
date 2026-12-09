# Validation, Numerical Verification and Parametric Design Study

## Comparison with the Darcy–Weisbach Pressure-Drop Correlation

The CFD methodology was assessed by comparing predicted duct friction losses
with estimates obtained from the Darcy–Weisbach equation and the smooth-wall
Colebrook friction-factor correlation.

The reference geometry was a straight square duct with a side length of
0.30 m. The computational domain extended over 20 m, with the pressure
difference evaluated across the downstream 5 m section. Simulations were
performed at mean inlet velocities of 4, 8 and 12 m/s.

The hydraulic diameter of the square duct was taken as 0.30 m. The
analytical reference pressure loss was calculated using

    Delta_P = f (L/D_h) (rho U^2 / 2)

where f is the Darcy friction factor, L is the evaluated length, D_h is
the hydraulic diameter, rho is the air density, and U is the bulk velocity.

| Velocity (m/s) | Reference (Pa) | CFD (Pa) | Deviation (%) |
|---:|---:|---:|---:|
| 4 | 3.020621 | 2.755001 | -8.7936 |
| 8 | 10.471279 | 9.597162 | -8.3478 |
| 12 | 21.756776 | 19.998246 | -8.0827 |

All three CFD results satisfied the prescribed ±10% pressure-drop
comparison criterion. The CFD predictions were consistently lower than
the correlation-based estimates by approximately 8–9%.

The comparison supports the suitability of the numerical approach for
the intended friction-loss study. However, the hydraulic-diameter
application of the smooth Colebrook correlation is an approximate
engineering reference for square-duct flow, rather than an independent
experimental validation of the complete velocity and turbulence fields.

## Mesh Sensitivity and Numerical Verification

Mesh sensitivity was investigated using multiple structured
hexahedral discretizations.

At 4 m/s, the reported coarse- and medium-mesh pressure losses were
approximately 2.75458 and 2.75500 Pa, respectively, giving a
difference of approximately 0.015%.

At 12 m/s, the reported coarse-, medium- and fine-mesh pressure losses
were approximately 19.9842, 19.9938 and 19.9982 Pa. The coarse-to-fine
change was approximately 0.070%.

These comparisons indicate low sensitivity of the selected integrated
pressure-loss quantity to the investigated mesh refinements. They do
not constitute a formal Grid Convergence Index analysis.

Additional numerical investigations considered computational-domain
length, axial velocity development, turbulence-model selection and
near-wall treatment. The standard k-epsilon model was retained for
the reported design study, while k-omega SST and SSG model cases were
preserved as supplementary sensitivity investigations.

## Fixed-Flow Parametric Design Study

Five square duct side lengths were evaluated at a constant volumetric
flow rate of 0.600 m3/s. The computational length was 20 m, and the
downstream 5 m section was used for the friction-pressure comparison.

| Side (m) | Velocity (m/s) | Delta P (Pa) | Delta P/L (Pa/m) |
|---:|---:|---:|---:|
| 0.20 | 15.000 | 48.502216 | 9.700443 |
| 0.25 | 9.600 | 16.606525 | 3.321305 |
| 0.30 | 6.667 | 6.906286 | 1.381257 |
| 0.35 | 4.898 | 3.273372 | 0.654674 |
| 0.40 | 3.750 | 1.709275 | 0.341855 |

Increasing the duct side length reduced the bulk velocity and the
frictional pressure loss. The reduction was most pronounced between
the smallest duct sizes, with progressively smaller absolute gains
from subsequent increments.

## Fan-Power and Annual-Energy Estimates

The fan power associated with the calculated duct-section resistance
was estimated from

    P = Q Delta_P / eta

where Q is the volumetric flow rate and eta is the assumed combined
fan-and-motor efficiency.

Annual energy was estimated using

    E = P t / 1000

with eta = 0.65 and t = 4000 operating hours per year.

| Side (m) | Friction-attributable power (W) | Annual energy (kWh) |
|---:|---:|---:|
| 0.20 | 44.7713 | 179.0851 |
| 0.25 | 15.3291 | 61.3164 |
| 0.30 | 6.3750 | 25.5001 |
| 0.35 | 3.0216 | 12.0863 |
| 0.40 | 1.5778 | 6.3112 |

The annual energy estimates decrease with increasing duct size.
However, the incremental saving from increasing the side length from
0.35 m to 0.40 m is only approximately 5.78 kWh/year, while the
cross-sectional area increases by approximately 30.6%.

The 0.35 m duct was therefore identified as a practical engineering
compromise among the five investigated sizes. The 0.40 m duct retained
the lowest predicted friction loss and associated energy requirement.
The selection of 0.35 m should not be interpreted as an independently
established global economic optimum.

## Scope and Data Provenance

The reported pressure differences describe the downstream 5 m of
the computational duct. The upstream portion provides flow development
and is not included in the reported friction-related energy estimates.

The estimates in this section exclude other HVAC system losses,
including filters, coils, fittings and terminal components. Those
effects are addressed separately in the fan–system interaction study.

The validation pressure data are taken from the saved OpenFOAM
post-processing outputs. The 8 m/s final-time pressure value is
preserved in the corresponding post-processing log. Mesh-sensitivity
values stated above follow the curated case index and will be
cross-checked against the retained numerical-study outputs during
final report assembly.
