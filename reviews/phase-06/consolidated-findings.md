# Phase 06 consolidated findings

Closed out 2026-12-10 against curriculum candidate `1.0.0-rc.1`. Independent reviewers were assigned by artifact. The evidence below covers the provisional laboratory.

| Area | Finding and disposition | Review |
|---|---|---|
| Data and rights | Archive availability could be confused with operational-vintage coverage. The gap checker now documents both uses. The tender documentation route was corrected and rights remain assigned to the exact dataset. | [Data engineering](data-engineering-review.md) |
| Forecast timing | Selecting quality before vintage could resurrect withdrawn data. The implementation now chooses the latest clock-eligible vintage before checking quality. Positive forecast lead separates issuance and delivery. Joint paths require ordered coordinates. | [Forecasting validity](forecasting-validity-review.md) |
| Forecast scoring and run provenance | The original runner could admit an extra series or scoring vintage and accept a timezone-naive origin. It now pins the declared target grid and release, requires explicit offsets, checks hashes before and after the run, and stages computation before reserving an output ID. | [Reproducibility](reproducibility-review.md) |
| Repository execution | Resolved the stale synthetic CSV serialization and checked that a missing or empty figure blocks a completed receipt. Corrected the notebook's metric prerequisite to the MAE lesson. The Linux workflow names the absolute locked interpreter for Quarto. | [Software and pedagogy](scientific-software-pedagogy-review.md) |
| Numbers and units | An overflowing interval cost could return a nonfinite value. It is now rejected. Forecast and energy cash computations retain their declared units and signs. | [Mathematical and numerical](mathematical-numerical-review.md) |
| Solver acceptance | Removed an undocumented relative tolerance. Reconstructed objective and primal residuals now use the documented absolute tolerance, with optimality reported by the solver. | [Optimization](optimization-infrastructure-review.md) |
| Battery | A directional power override could exceed the declared rating with no shared inverter limit. Inconsistent overrides are now rejected. The calibrated state and gross cash still match the independent calculation. | [BESS](bess-infrastructure-review.md) |
| Industrial flexibility | Independent reconstruction confirmed the feasible reference and shifted schedules and classified the difference as energy-only savings. Real process equivalence, tariffs, rebound and peak billing remain outside the calibration. | [Industrial flexibility](industrial-flexibility-infrastructure-review.md) |

No unresolved defect blocks the synthetic calibration suite. Archived receipt evidence, provider contracts, licensed historical inputs, and the controlled use of those inputs remain future lesson-specific requirements. The final replay and limitations are recorded in the [readiness report](final-computational-readiness-report.md).
