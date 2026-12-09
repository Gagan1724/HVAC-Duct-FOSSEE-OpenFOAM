# Python-Based Automation of the Parametric CFD Study

## Objective

A Python-based automation workflow was developed to streamline
the preparation, execution and post-processing of multiple OpenFOAM
cases. The automation was applied to the investigation of frictional
pressure losses in straight square HVAC ducts with different
cross-sectional dimensions.

Five duct side lengths, ranging from 0.20 m to 0.40 m, were
investigated at a constant volumetric flow rate of 0.600 m3/s.

## Automated Case Generation

The automation program uses a reference OpenFOAM case as the basis
for generating the individual parametric configurations. The
geometry, mesh discretization and inlet conditions are adjusted
according to the selected duct side length.

The inlet velocity is calculated from the specified volumetric
flow rate and duct cross-sectional area:

    U = Q / A = Q / D^2

where U is the mean inlet velocity, Q is the volumetric flow rate,
A is the cross-sectional area and D is the side length of the
square duct.

The computational domain length was maintained at 20 m, with
the downstream 5 m used for pressure-loss evaluation.

## Mesh Generation and Verification

The cases employ structured hexahedral meshes generated using
the OpenFOAM blockMesh utility.

The transverse mesh resolution is 32 x 32 cells for each duct
configuration. The axial cell count varies with duct size.

The automation includes mesh-generation and mesh-quality checks
using blockMesh and checkMesh, respectively. The generated case
dictionaries are also subjected to input-consistency checks.

## Parallel CFD Execution

The numerical solution is obtained using the steady-state
incompressible solver simpleFoam.

The computational domain is decomposed into eight subdomains
using decomposePar. The solver is then executed in parallel
using MPI.

Following a successful solver execution, reconstructPar is
used to reconstruct the latest available solution fields.

The automation records execution output in case-specific
log files to support inspection and diagnosis.

## Post-Processing

The automation workflow includes functions for extracting
area-averaged pressure and velocity quantities from selected
cross-sectional planes.

The downstream pressure loss is evaluated using the mean
kinematic pressure sampled at x = 15 m, together with the
zero-reference outlet pressure at x = 20 m.

Dimensional pressure differences are obtained by multiplying
the kinematic pressure difference by the air density.

The saved pressure-loss results are subsequently used to
calculate friction-related fan power and annual energy
consumption.

The automation also includes a yPlus post-processing step for
assessing near-wall mesh treatment.

## Parametric Study Results

| Duct side (m) | Inlet velocity (m/s) | Pressure loss (Pa) |
|---:|---:|---:|
| 0.20 | 15.000 | 48.502216 |
| 0.25 | 9.600 | 16.606525 |
| 0.30 | 6.667 | 6.906286 |
| 0.35 | 4.898 | 3.273372 |
| 0.40 | 3.750 | 1.709275 |

The automated reproduction cases produced the pressure-loss
values documented in the corresponding case index and
automation results log.

## Reproducibility and Implementation

The automation was implemented using Python 3 and the OpenFOAM
command-line utilities.

The recorded configuration uses OpenFOAM v2412 and eight MPI
processes. Individual input cases and the corresponding
post-processing results are retained for inspection.

The original automation script uses project-specific directory
paths. A portable version and its installation instructions
should therefore be prepared as part of the final submission.

The individual Allrun scripts provided in the submission cases
offer an additional means of reproducing the numerical solution
without executing the complete Python parameter-generation
workflow.
