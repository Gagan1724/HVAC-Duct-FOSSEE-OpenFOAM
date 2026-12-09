# Fan-System Interaction and Control Analysis

## Objective

The duct CFD results were extended to investigate how a
selected fan interacts with a conceptual HVAC system
comprising straight ductwork, a filter, a cooling coil,
connections, an elbow and a discharge boundary.

The analysis was based on the 0.30 m square duct case
at a target airflow of 0.600 m3/s. This reference
configuration is distinct from the 0.35 m duct selected
in the baseline economic comparison.

The system assessment combined the saved CFD friction
result with manufacturer component data and engineering
loss correlations.

## System Resistance Model

The proposed HVAC system contained the following
pressure-loss contributions at the target airflow:

| Component | Pressure loss (Pa) |
|---|---:|
| Developed 5 m straight duct | 6.906 |
| Clean filter | 47.608 |
| Cooling coil | 90.180 |
| 90-degree elbow | 4.711 |
| Ideal free discharge | 26.667 |
| Coil-to-fan transition | 2.399 |
| Intake | 0.370 |
| Filter-plenum reducer | 0.148 |
| Fan-outlet transition A | 2.633 |
| Fan-outlet transition B | 1.024 |
| Total | 182.646 |

The straight-duct contribution was obtained from the
existing OpenFOAM simulation.

The filter and cooling-coil contributions were estimated
from manufacturer information. Connection and fitting
losses were calculated using the adopted geometries and
engineering pressure-loss coefficients.

The clean filter and cooling coil contributed
approximately 75.4% of the calculated total resistance.

The proposed component geometry and operating conditions
were not independently verified as a complete installed
HVAC system.

In particular, the cooling-coil catalogue conditions
differ from the air-property basis of the original
isothermal duct CFD model.

## Fan Performance Representation

The selected reference fan was the Soler & Palau
KABB-3000/315 ECOWATT.

Manufacturer performance curves were digitized for
nominal control signals of 4, 6, 8 and 10 V.

A nominal fan discharge area was used to estimate
discharge velocity pressure when converting the
published static-pressure curves into an estimated
total-pressure basis.

The resulting fan performance curves were compared
with the modeled system resistance.

The baseline system resistance was assumed to vary
quadratically with volumetric flow rate:

    Delta_P_system(Q)
      = 182.646 * (Q / 0.600)^2

This relationship is an analytical approximation,
not a full flow-dependent CFD simulation of the
complete HVAC system.

## Predicted Fan Operating Points

| Signal (V) | Airflow (m3/s) | Electrical input (W) |
|---:|---:|---:|
| 4 | 0.243830 | 29.54 |
| 6 | 0.404420 | 95.33 |
| 8 | 0.566451 | 239.81 |
| 10 | 0.724246 | 487.28 |

The predicted 8 V operating point supplied approximately
5.59% less airflow than the target value.

The predicted 10 V operating point exceeded the target
flow by approximately 20.71%.

An intermediate control setting was therefore
investigated to approximate the required airflow
without relying on a full-speed throttling arrangement.

## Intermediate Control Estimation

Two analytical methods were evaluated.

The first estimated the required signal by interpolating
the available fan pressure curves at the design airflow.

This produced an estimated control signal of 8.367 V.

The second method used fan affinity relationships and
manufacturer speed information to estimate a rotational
speed of approximately 1504 rpm.

With an assumed linear relationship between rotational
speed and control voltage over the investigated range,
the corresponding signal was approximately 8.431 V.

The two estimates therefore indicated an intermediate
signal near 8.4 V.

Electrical input estimated from the available reference
curves was approximately 280.0 to 285.0 W at the target
airflow.

For 4000 annual operating hours, the corresponding
energy estimate was approximately 1120 to 1140 kWh.

These values represent conditional predictions rather
than measurements of intermediate-control performance.

## Sensitivity and Interpretation

Additional analytical scenarios examined the
sensitivity of the operating-point predictions to
assumptions concerning component resistance,
flow-scaling behavior and the fan representation.

The sensitivity calculations are illustrative
engineering scenarios and should not be interpreted
as statistical confidence intervals.

The results indicate that fan selection and speed
control depend on the resistance of the complete HVAC
system, not solely on the friction of the straight duct.

The comparison also demonstrates why the small
frictional power associated with the reference
5 m duct cannot be interpreted as the electrical
consumption of the complete fan-system arrangement.

## Limitations

The system model uses proposed connection geometry,
clean-filter data, selected cooling-coil conditions,
engineering fitting correlations and an idealized
free-discharge assumption.

Potential fan system effects, component installation
details, filter loading and nonuniform flow at the
fan outlet have not been quantified.

The nominal fan discharge area is used as an
approximation in the pressure-basis conversion.

Intermediate-voltage performance was estimated by
interpolation and affinity relationships. The
actual voltage-speed mapping and motor-controller
efficiency at that setting require verification.

Consequently, the operating points and electrical
inputs should be treated as preliminary design
estimates rather than experimentally validated
predictions.

## Source Records

- 02_Design_Study/HVAC_duct_Q0p6_D0p30/
- 09_Fan_System_Interaction/02_Manufacturer_Data/
- 09_Fan_System_Interaction/10_Consolidated_Connections_Stage4F/
- 09_Fan_System_Interaction/11_Fan_System_Operating_Point_Stage5/
- 09_Fan_System_Interaction/12_Stage6_Sensitivity_Verification/
- 09_Fan_System_Interaction/14_Intermediate_Control_Stage8/

The manufacturer and engineering correlation references
will be included in the final report bibliography.
