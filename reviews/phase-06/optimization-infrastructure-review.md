# Independent optimization infrastructure review

Reviewer `p06_quant_closeout` · Implementer `p06_assets` · 2026-12-10. Review covers the small continuous LP and status boundary. The algorithmic work is limited to a provisional solver reference.

The hand formulation buys `x₁` and `x₂` in MWh, each between zero and one. The equality is `x₁ + x₂ = 1.5`. Substitution makes the objective `120 − 40x₁` EUR and restricts `x₁` to [0.5, 1]. Its minimum occurs at (1, 0.5) and costs 80 EUR. Raising need to 2.5 MWh is infeasible because total offer capacity is 2 MWh. The locked HiGHS replay returned statuses 0 and 2 respectively. The optimum had zero equality, inequality and bound violations. The infeasible case returned no objective or decision. A separate one-variable probe with price −20 and an upper constraint of 0.5 yielded a binding solution with objective −10 EUR.

The wrapper discards a vector from a nonoptimal solver status. Fixtures mock inaccurate objectives and primal violations even when the solver reports success. For general inputs, independent recomputation verifies primal feasibility and consistency of the reported objective. Solver status supplies the additional optimality claim. This check is not an independent optimality certificate for arbitrary problems. The manually characterized calibration establishes optimality for its two variables. [Optimization source](../../companion/src/qpt_lab/optimization.py) · [Tests](../../tests/test_lab_assets.py)

**P06-OPT-01 · Minor, resolved.** The receipt originally reported an absolute tolerance of `1e-8`, while the code also used an unreported objective relative tolerance of `1e-10`. A controlled solver double reported 1e12 + 50 EUR on a fixed point with reconstructed objective of 1e12 EUR. The revised implementation uses only the declared absolute tolerance and rejects that vector and objective. The zero-discrepancy Phase 06 result still passes at `1e-8`.

The calibration uses an illustrative continuous purchase problem. Modelling binaries, stochastic or robust recourse, product commitments and non-anticipativity requires a lesson-scoped formulation and tests.
