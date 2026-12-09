# FOSSEE HVAC Case Study — Editorial and Submission Review Notes

**Status:** Earlier master report draft retained for comparison. These notes are *not* part of the technical report.

## Prepared

- The editable master report follows the FOSSEE case-study template's principal sections: Introduction, Problem Statement, Governing Equations, Simulation Procedure, Results and Discussion, and References.
- A 96-word case-study abstract is included. The accompanying internship guidelines also call for a **separate one-page abstract**; confirm whether both are required for this submission.
- Figures use the original study's validation, CFD, energy and cost plots wherever appropriate. A clear domain schematic and two clean fan-system charts were authored from the provided dimensions and numerical outputs, avoiding the conversational stage-number figure titles.
- Main CFD values, convergence record, pressure-conversion method, air properties, mesh counts, case inventory, economic outputs and fan-system calculations were checked against user-provided archived results.
- The DOCX and PDF were visually rendered and checked for figure/caption separation and pagination.

## Must complete before final submission

1. Author and affiliation have been filled: Korupolu Gagandeep; Department of Mechanical Engineering, IIT (ISM) Dhanbad.
2. Verify the **original** 8 m/s pressure sample's provenance in `log.postProcess.pAvg_x15` and retain that log in the supporting evidence.
3. Confirm reference edition/pages for smooth Colebrook, the BEE tariff/discount baseline, ASHRAE coefficients and service life, TROX filter, and ruck coil. The current report's bibliography contains only references sufficiently identified from available records. The CPWD rate of ₹1,213/m² was verified against the official **CPWD DSR (E&M), item 30.12.2.1**, available at https://cpwd.gov.in/Publication/DSR_EM_2025.pdf .
4. Recheck all cited numerical-study mesh-sensitivity results against the source logs before final technical sign-off. They follow the project case index at present.
5. Perform a **disposable-copy** execution/cleanup test for `Allrun` and `Allclean`. Five input cases pass the structural and shell-syntax checks but have **not** been proven to reproduce CFD from scratch yet. No simulation runs were started for this drafting task.
6. Confirm the FOSSEE top-level archive hierarchy: a runnable case folder must contain `0`, `constant`, `system`, `Allrun`, `Allclean` and `README`; complete report, plots and figures must be included in the one compressed archive.
7. Add a formal contents page/list of figures/list of tables if required by the mentor's preferred expanded report format. The supplied two-page case-study template itself is shorter.
8. Make the separate one-page abstract and ensure plagiarism/originality screening is completed before uploading.

## Technical interpretation that must be preserved

- The duct CFD work reports **developed 5 m section friction**, with 15 m of upstream computational development. It does not represent full-system fan electricity.
- The **0.35 m** duct is the baseline lowest annualized cost **among five tested sizes**, and the margin to 0.40 m is only about ₹2.34/year. Do not generalize this to a universal optimum.
- The fan–system extension refers to the **0.30 m reference CFD duct** and a **conceptual, analytically modeled HVAC system**. The 182.646 Pa resistance and 8.4 V control estimate are conditional design estimates, not measurements.
- Prior Markdown stage notes and original CFD case dictionaries should be retained as working/provenance records. Rewrite/prepare clean report and submission versions instead of overwriting originals.
