# Independent code snippet review

Reviewer `root` · 2026-12-02 · Initial listings by `p05_calibration`. Reviewed the original numerical intent independently and revised names, failure wording and tolerance after the separate quantitative review. The spot checks below execute the revised files. See the [independent mathematical review](mathematical-pedagogy-review.md) for a separate check of the revised quantitative reasoning.

| Listing | Actual result | Failure or boundary check |
|---|---|---|
| Seasonal persistence | Forecasts 54, 55, 59 EUR/MWh. Errors 8, −7, 0 EUR/MWh. MAE 5.0 EUR/MWh. | Hour-157 receipt and a missing record each block slot 169 at origin 156. The cell exits before scoring. The surrounding text now explains how a multi-origin evaluation would record coverage. |
| Battery balance | Stored energy 0.50, 1.45, 0.50 MWh. Gross energy cash flow 32.20 EUR. | A 1.4 MWh usable capacity rejects the schedule. The revised equality check applies the stated absolute tolerance alone. |
| Industrial schedule | 112.00 EUR baseline, 82.00 EUR shifted, 30.00 EUR difference. | A 1.10 MW cap rejects the original shifted schedule. The feasible 0.80 and 0.20 MW process schedule yields 18.00 EUR of energy-only savings. |

Each fenced Python body was extracted from its source and executed in a fresh interpreter. The variant checks changed only the declared synthetic inputs. The examples use the standard library, unit-bearing names and local deterministic inputs. The battery and industrial code checks feasibility of the displayed schedules. The industrial least-cost argument is in prose. The market calculation is deliberately hand-computable.

The completed listing anchors have captions and prose references. For non-calibration code, the published source and accompanying experiments are governed by the [code policy](../../CODE_POLICY.md). The [rendering review](publication-rendering-review.md) records execution through Quarto.
