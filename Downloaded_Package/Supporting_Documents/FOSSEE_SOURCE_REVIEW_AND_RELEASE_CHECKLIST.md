# FOSSEE HVAC — Source Review and Release Checklist

**Report:** `FOSSEE_HVAC_Case_Study_FINAL.docx` and PDF  
**Author:** Korupolu Gagandeep  
**Affiliation:** Department of Mechanical Engineering, IIT (ISM) Dhanbad  
**Status:** source-reviewed report draft; not approved as a final submission

## Completed in this step

- Reopened the prior 12-page master report, the FOSSEE template and internship guidelines, and the project source-and-page-number register.
- Reworked the bibliography so that fan, filter, coil, duct-cost and fitting sources appear rather than only CPWD/OpenFOAM/fan catalogue.
- Preserved the distinction between 0.35 m baseline economic screening and 0.30 m reference fan–system modeling.
- Retained the confirmed main CFD result: D=0.30 m, 0.600 m³/s, 679 SIMPLE iterations, 6.906286 Pa developed 5 m loss.
- Documented the coil estimate as an interpolation between 77.7 Pa at 2,000 m³/h and 93.3 Pa at 2,200 m³/h under a specified 25% ethylene-glycol/32°C/40% RH catalogue condition. An alternative tabulation in the archived project notes yields 88.80 Pa. These must not be merged without matched conditions.
- Prepared a separate one-page abstract containing the physical problem, geometry, model and main findings.
- Render-checked the revised DOCX and standalone abstract.

## Reference verification status

| Source / claim | Review outcome |
|---|---|
| CPWD DSR (E&M) item 30.12.2.1, ₹1,213/m² | Supported by the official CPWD PDF text, printed p. 228 |
| TROX PFG, 490×592×600 mm, 2,800 m³/h at 80 Pa | Supported by the manufacturer's product information; 47.608 Pa at 2,160 m³/h is a **project Q² estimate** |
| ruck KWRI 9030 01, 25% glycol, 77.7/93.3 Pa | Values located in an available published manufacturer data-sheet copy; 90.18 Pa is the project's interpolation |
| Alternative KWRI data producing 88.80 Pa | Recorded in the project's source register; comparison requires ensuring identical thermal/coolant conditions |
| BEE design-guide example tariff ₹10.31/kWh and discount 3% | Project register supplies an archival reference, but the formerly cited direct URL currently redirects; use these as **adopted illustrative assumptions**, not an independently verified present tariff |
| ASHRAE fittings and duct-design coefficients | Project reference register identifies handbook/technical supplement; verify the exact adopted fittings and coefficient lookups before final sign-off |
| Fan manufacturer control curves | Project retains digitized catalogue curves; intermediate 8.4 V control estimate remains calculated rather than measured |
| Numerical-study mesh-sensitivity comparisons | Values currently follow the case inventory; match individual source logs before treating as independently reverified |

## Required before submitting to FOSSEE

- [x] Author and affiliation inserted in both reports and the abstract.
- [ ] Confirm whether the mentor requests a title page, TOC, list of figures and list of tables; omit calendar dates and clock times throughout the submitted documents.
- [ ] Confirm that the abstract/case study is not already listed in the FOSSEE completed case-study repository.
- [ ] Complete bibliography verification, including the archived BEE source and detailed ASHRAE coefficients.
- [ ] Preserve original 8 m/s validation `log.postProcess.pAvg_x15`; reference data file at final time is absent.
- [ ] Retain the validation and numerical verification provenance, not only the three summary CSVs.
- [ ] Check cross-case differences and portable path handling in the Python automation before packaging its code.
- [ ] Execute a disposable-copy **cleanup smoke test**, then obtain consent before any new solver run. No new CFD runs have been started.
- [ ] Validate that each case in the final ZIP contains `0`, `constant`, `system`, `Allrun`, `Allclean`, and `README` and that the complete report, plots, images and code are present.
- [ ] Perform originality/plagiarism review. Supplied FOSSEE guideline states rejection for plagiarism score ≥ 12%.
- [ ] Upload via the FOSSEE case-study submission portal after mentor/guide review.

## Preservation rule

Do not overwrite the user's completed `~/HVAC_Duct_Project` solver cases, geometry, meshes, boundary conditions, logs, result CSVs or historical Markdown records. Stage polished source documents in `~/HVAC_Duct_FOSSEE_Submission` and use disposable case copies for tests.

## Presentation requirements

- The first-page logo is taken from the provided FOSSEE logo image matching the report template; it is not AI-generated.
- No report date, review date or clock timestamp is printed. Scientific operating durations and annual energy quantities are retained because they define the calculations.
- Bibliography entries display source names and URLs without a publication-year field; the requested date-free format may differ from strict APA expectations.
