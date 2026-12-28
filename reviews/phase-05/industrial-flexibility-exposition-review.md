# Independent industrial flexibility exposition review

Reviewer `p05_sample_review` · 2026-12-02 · Initial `sample-industrial-flexibility.qmd` · Case configuration 0.1.0. The sample author and reviewer are separate. The review covers the process envelope, meter boundary, comparable service and energy-cost interpretation.

## Independent reconstruction

| Schedule | Process demand, MW | Metered energy, MWh | Total energy cost |
|---|---|---|---:|
| Baseline | 0.50, 0.50 | 0.80, 0.80 | 112 EUR |
| Shifted | 1.00, 0.00 | 1.30, 0.30 | 82 EUR |
| Exercise with 1.10 MW cap | 0.80, 0.20 | 1.10, 0.50 | 94 EUR |

Each schedule supplies 1 MWh to the same divisible task and 0.60 MWh to nonshiftable demand before the end of the second hour. Both base-case schedules satisfy the process and site limits. With the exercise cap, the cheapest slot has at most 1.10 minus 0.30, or 0.80 MW, available for the process. A shift of an additional MWh into that slot would lower energy cost by 60 EUR, so the cost-minimizing schedule fills the slot to its feasible maximum and supplies the remaining 0.20 MWh in the second hour. The existing baseline remains feasible and its cost remains 112 EUR. The exercise therefore yields 18 EUR of energy-only savings. The original shifted result is 30 EUR of energy-only savings.

## Findings

| ID | Severity | Location and revision |
|---|---|---|
| P05-IND-01 | Major | The worked example labels the input a tariff and the listing discussion calls each rate a contract price. The case specifies only given time-dependent energy rates. Use energy price throughout. Name the exclusions that matter to a cost comparison, particularly demand charges and committed volumes. |
| P05-IND-02 | Minor | The meter boundary section gives an import limit in MW without explaining its time basis. Define constant process and fixed loads within each illustrated hour, so a feasible modeled level respects the cap throughout that hour. Limit any generalization to the relevant meter, contract or equipment interval. |
| P05-IND-03 | Minor | The example computes the 30 EUR cost change but leaves the trade-off in a later caveat. Connect the 0.50 MWh shift directly to a 0.50 MW increase in modeled site peak, from 0.80 to 1.30 MW, and explain why a peak charge can change which schedule costs less. |

Section 2.3.2 of the cited study checks a candidate milling schedule against maximum and minimum silo fill. This is appropriate support for treating material inventories as a feasibility constraint. The synthetic process assumes divisibility and equal energy per batch, so a reader can verify equivalent service within the model. A real operating comparison needs validated volume, quality, timing, inventories and energy after the shift. [Summerbell et al., §§2.3.1–2.3.3](https://api.repository.cam.ac.uk/server/api/core/bitstreams/0ca8a8dd-ec64-4899-8c31-0817d722b4f4/content)

**Initial verdict.** The energy, capacity, deadline and arithmetic checks pass. Revise the price and meter terminology before accepting the sample for calibration. The modeled schedule is feasible under its stated simplifications, and its cost does not establish a site's bill reduction.

## Independent recheck after revision

The worked example and listing use energy prices. The meter section specifies constant powers within each interval. The interpretation gives the 0.50 MW site peak increase and explains how a peak charge or committed purchase volume could change the result. P05-IND-01 through P05-IND-03 are resolved. The estimated shift remains 30 EUR of energy-only savings under the original assumptions. **Disposition.** Ready for provisional editorial calibration within the stated assumptions.
