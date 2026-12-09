# Economic Assessment of Square HVAC Duct Sizes

## Objective and Method

An annualized cost analysis was performed to evaluate the
trade-off between duct installation cost and the electricity
required to overcome straight-duct frictional resistance.

Five square duct side lengths between 0.20 m and 0.40 m were
considered at a fixed airflow of 0.600 m3/s.

The physical duct length considered for costing was 5 m,
corresponding to the downstream pressure-loss evaluation
section of the CFD model.

## Cost Model

The analysis used the following baseline assumptions:

| Parameter | Value |
|---|---:|
| Duct material | 0.63 mm galvanized steel sheet |
| Adopted installed duct rate | Rs 1,213/m2 |
| Electricity tariff | Rs 10.31/kWh |
| Discount rate | 3% |
| Service life | 30 years |
| Annual operating duration | 4,000 h |
| Assumed combined fan efficiency | 65% |

For a square duct with side D and length L, the sheet area
was estimated as:

    A_sheet = 4 D L

The initial duct cost was calculated from sheet area and
the adopted unit duct rate.

The capital recovery factor was evaluated using:

    CRF = i(1+i)^n / [(1+i)^n - 1]

where i is the annual discount rate and n is the service
life in years.

The resulting capital recovery factor was 0.051019.

Annualized cost was evaluated as:

    C_total = C_initial * CRF + E_annual * C_electricity

The source of the adopted cost parameters is described in
the project economic-analysis record. Bibliographic details
will be verified before final report submission.

## Results

| D (m) | Initial cost (Rs) | Annualized duct (Rs/yr) | Electricity (Rs/yr) | Total (Rs/yr) |
|---:|---:|---:|---:|---:|
| 0.20 | 4852.00 | 247.55 | 1846.37 | 2093.91 |
| 0.25 | 6065.00 | 309.43 | 632.17 | 941.60 |
| 0.30 | 7278.00 | 371.32 | 262.91 | 634.22 |
| 0.35 | 8491.00 | 433.20 | 124.61 | 557.81 |
| 0.40 | 9704.00 | 495.09 | 65.07 | 560.16 |

At the baseline electricity tariff, the lowest calculated
annualized cost among the five investigated cases was
Rs 557.81/year for the 0.35 m duct.

The 0.40 m duct gave a closely comparable annualized cost
of Rs 560.16/year, despite having the lowest frictional
energy consumption.

## Sensitivity to Electricity Tariff

The calculated break-even tariff between the 0.35 m and
0.40 m cases was approximately Rs 10.72/kWh.

Below this tariff, the 0.35 m duct has a lower calculated
annualized cost under the adopted assumptions. Above the
break-even tariff, the 0.40 m duct becomes less expensive
on the same basis.

The difference at the baseline tariff is approximately
Rs 2.34/year, indicating that the preferred design is
sensitive to the economic parameters.

## Discussion

The results demonstrate that minimizing frictional pressure
loss does not necessarily minimize annualized duct cost.

Increasing duct dimensions reduces friction-related
electricity consumption but increases material and
installation expenditure.

The 0.35 m duct represents the minimum-cost case among
the five modeled dimensions for the stated assumptions.
Its economic advantage over the 0.40 m alternative is
small and should not be interpreted as a universal
optimum.

The analysis excludes insulation, fittings, acoustic
constraints, installation-space requirements, maintenance,
electricity-price escalation and the costs associated
with other HVAC components.

The operating-energy estimates in this chapter concern
only the developed 5 m straight-duct friction loss.

## Source Records

- 04_Results/economic_lifecycle_analysis.csv
- 04_Results/ECONOMIC_LIFECYCLE_ANALYSIS.md
- 04_Results/design_study_results.csv
- 05_Scripts/economic_lifecycle_analysis.py
