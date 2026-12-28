# Independent worked example review

Reviewer `p05_pedagogy` · 2026-12-02 · Samples authored by `p05_calibration`

I recomputed all examples and exercises using exact decimal inputs represented as rational numbers in Python. I separately extracted and executed each of the three Quarto Python cells in a fresh isolated Python process with a 30-second timeout. The four first-read normalized SHA-256 prefixes were `9cfc9154a348` (market), `98298d5e63a8` (forecast), `f7e9c008fb87` (battery), and `6a8f985d23cf` (industrial). The following values matched the examples and code output.

| Sample | Independent reproduction | Exercise check |
|---|---|---|
| Electricity economics | The delivered-energy cost components are 60, 25 and 4 EUR/MWh. The 89 EUR/MWh sum leaves 6 EUR for a 1 MWh sale at 95 EUR/MWh. | Fuel at 42 EUR/MWh raises marginal cost to 99 EUR/MWh and leaves a 4 EUR loss on that increment under the same conditions. |
| Statistical forecasting | Lagged prices give 54, 55 and 59 EUR/MWh. Observed minus forecast gives 8, −7 and 0 EUR/MWh. MAE is 5 EUR/MWh. | Delaying the receipt for lagged slot 1 to hour 157 removes the input for target 169 at origin 156. Evaluation on different target sets would confound model comparison with target selection. |
| Battery dispatch | Stored energy is 0.50, 1.45 and 0.50 MWh. The discharge delivers 0.9025 MWh and gross cash flow is 32.20 EUR. The gross break-even sale price is about 44.32 EUR/MWh. | A 3 EUR fixed charge raises the unrounded break-even to `43 / 0.9025` EUR/MWh, about 47.65 EUR/MWh. A different final state changes the energy held when the two policies are compared. |
| Industrial flexibility | Whole-meter energy is 1.60 MWh on each schedule. Moving 0.50 MWh from 100 to 40 EUR/MWh reduces cost from 112 to 82 EUR. | At a 1.10 MW meter cap, fixed load of 0.30 MW leaves 0.80 MW of process power in the cheaper interval. Assign 0.80 and 0.20 MW to the task. This preserves 1 MWh and gives metered power of 1.10 and 0.50 MW. Cost is 94 EUR, 18 EUR below the baseline. |

The market figure's bars, labels, unit and accessible description agree with the cost table. Its axis begins at zero, and separate labels communicate the values in grayscale. The review inspected the source PNG. Publication placement and rendered accessibility are covered separately. [Calibration figure](../../editorial/calibration-samples/figures/marginal-cost-components.png)

| Finding | Severity | Required correction and disposition |
|---|---|---|
| WE-01 · Numerical tolerance | Minor | The battery cell retained a default relative tolerance and the industrial cell used a default closeness threshold. Revised cells both specify `rel_tol=0.0, abs_tol=1e-12`. Verified closed. |
| WE-02 · Quantity names | Minor | The battery efficiency and elapsed-duration names needed alignment with the notation map. The forecast's price arrays needed a consistent basis. Revised battery uses `duration_hours`, `charge_efficiency_fraction` and `discharge_efficiency_fraction`. Revised forecast uses explicit price-unit names for observed and forecast arrays and explains the historical record fields. Verified closed. |

I extracted and reran all three revised Python cells with the same isolated procedure. The outputs listed above matched exactly. Revised source SHA-256 prefixes were `2fc500757bbf` (market), `b509e9cd83d8` (forecast), `0e2fa78af86d` (battery), and `62416837f935` (industrial). The computations use constructed inputs.

**Disposition · Pass for author review.** Both worked-example findings are closed in the inspected revisions.
