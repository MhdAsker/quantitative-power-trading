# Independent battery infrastructure review

Reviewer `p06_quant_closeout` · Implementer `p06_assets` · 2026-12-10. Replayed the central case and distinct feasible and rejected operations under the locked laboratory.

| Boundary or cash item | Independently calculated |
|---|---:|
| Opening energy | 0.50 MWh |
| Withdrawal from grid for charging | 1.00 MWh |
| Energy stored after charging | 1.45 MWh |
| Stored energy withdrawn in second interval | 0.95 MWh |
| Grid injection after discharge losses | 0.9025 MWh |
| Terminal energy | 0.50 MWh |
| Sold energy value | 72.20 EUR |
| Purchase cost | 40.00 EUR |
| Gross energy-only cash | 32.20 EUR |

The precharge inventory plus the efficiency-adjusted charging input gives 1.45 MWh. A 0.95 MWh decrease in stored energy permits delivery of 0.9025 MWh. In one-hour intervals, the respective power magnitudes are 1 and 0.9025 MW. The terminal target equals opening energy, so the idle schedule is a comparable reference with zero gross cash. At constant power the stored-energy trajectory is monotone within each interval. Boundaries therefore suffice for the tested continuous constraints.

An independent asymmetric-efficiency probe used 0.95 charging efficiency, 0.8 discharging efficiency, 1 MW charging over 15 minutes and 0.19 MW discharging over one hour. Inventory moved 0.50 → 0.7375 → 0.50 MWh. Direct probes rejected charging in an unavailable interval, concurrent charge and discharge, and commitments that the energy-only model cannot account for. The implementing tests also check capacity, minimum state, separate inverter limit, power and terminal target. [Case configuration](../../CASE_STUDY_CONFIG.yaml) · [Battery and site reference](../../companion/src/qpt_lab/assets.py) · [Tests](../../tests/test_lab_assets.py)

**P06-BESS-01 · Major for a changed configuration, resolved.** Supplying 2 MW in each directional override while declaring a 1 MW asset rating, omitting the inverter limit and allowing 4 MWh of stored energy initially admitted 2 MW charging. The revised calibration rejects directional limits above the declared rating. The central 1 MW case still reproduces 32.20 EUR of gross cash.

The implementation is a feasibility check for an assumed interval schedule. It requires the caller to supply a continuous, correctly elapsed grid. A future dispatch optimizer must enforce charge and discharge modes explicitly when relaxation could make simultaneous action attractive, and must allocate the same physical capacity across reserve and commercial obligations. The present calibration makes no claim about market qualification, operational delivery, measured profitability or settled revenue.
