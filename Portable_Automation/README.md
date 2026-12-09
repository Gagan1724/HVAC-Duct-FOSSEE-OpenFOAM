# Portable Python Automation

## Overview

This package contains the Python workflow used to generate,
verify, execute and post-process the five square-duct
parametric configurations.

The investigation uses a constant volumetric flow rate
of 0.600 m3/s and duct side lengths of 0.20, 0.25,
0.30, 0.35 and 0.40 m.

## Software

- Python 3
- OpenFOAM v2412
- MPI for parallel solver execution

## Project Structure

- 02_Design_Study/: Clean reference OpenFOAM case
- 05_Scripts/: Portable automation script
- 08_Automation/Cases/: Generated parametric cases
- 04_Results/: Automation results and logs

## Automation Workflow

The Python program supports case generation, input
verification, structured mesh generation, mesh checking,
parallel simpleFoam execution, reconstruction and
post-processing.

The reference case contains the original OpenFOAM
input dictionaries without generated solution fields.

## Running Instructions

Activate the OpenFOAM v2412 environment.

From the Portable_Automation directory, inspect
the available command-line options:

    python3 05_Scripts/automate_parametric_study.py --help

Review the options and generated input cases before
starting a CFD execution.

The program resolves its working directories relative
to its own location rather than a fixed home directory.

## Results

The primary CFD design-study results are supplied
separately in the submission's Results directory.

This portable automation package is provided to
support independent reproduction of those results.
Its execution must be verified before final release.
