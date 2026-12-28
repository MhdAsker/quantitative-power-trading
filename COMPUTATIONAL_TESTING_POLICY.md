# Computational testing policy

Routine tests use small deterministic offline fixtures. The [locked environment](ENVIRONMENT.md) is the verification baseline. Run the existing governance validators first. Run the full tests, check fixture reconstruction, execute the registered snippets and fresh-kernel notebook, and then run the calibration suite if making or reviewing code that changes a reported result.

| Area | Evidence required |
|---|---|
| Time and data | UTC normalization, DST interval counts and fold handling, product boundaries, gap and duplicate detection, declared units, separate observation and arrival clocks, typed storage and provenance. |
| Forecasting | Exact delivery and origin alignment, missing and later revisions, future observed data rejection, chronological folds, label maturity, paired metrics and dependency checks for joint scenarios. |
| Mathematical and physical | Hand-worked dimensions, signs, tolerances, feasible terminal states, energy conservation, and negative and zero prices where meaningful. |
| Optimization | Separate solver status, residual and bound checks, objective reconstruction, and an infeasible reference. Report numeric tolerance, with scaling appropriate to the benchmark. |
| Publication | Test the authoritative listing source and actual stdout. Use clean notebook kernels and validate the figure inputs, outputs, units and accessible description. |
| Registry and case continuity | Verify data and experiment IDs, versions, content hashes, snippet and equation links, and approved case assumptions. |

Report the commands, environment, actual counts, failures, skipped checks and reasons. A passed unit test covers that fixture and its stated invariant. Evidence for data rights, trading decisions, process equivalence and research applicability still requires review. Authorize and report any provider integration checks separately from ordinary CI.

Validate synthetic CSV or Parquet with the [energy data command](scripts/validate_energy_data.py). Use `scripts/generate_lab_fixtures.py` to check that the synthetic CSV still reproduces. Run `scripts/validate_lab.py --execute` after the locked publication group is installed. Quarto renders use independent configurations for the root book and Phase 05 editorial samples. Phase 06 notebooks and experiment outputs remain companion artifacts.
