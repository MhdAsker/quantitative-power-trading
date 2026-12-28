# Independent scientific software and pedagogy review

Reviewer `p06_system_closeout` · 2026-12-10. This review covers the Phase 06 cross-integration authored by other contributors. It checks dependency and CI reproducibility, fixture reconstruction, snippet and notebook execution, artifact receipts, and the calibration's place in the proposed reader sequence.

## Independent checks

| Area | Observed result |
|---|---|
| Dependency lock | `uv lock --check` succeeded and resolved 118 packages. The lock includes distribution hashes and platform markers. The reference commands used the locked groups in the existing Windows Python 3.12 environment. The GitHub workflow includes a locked setup and an absolute project interpreter path for nested Quarto execution. |
| Registered executable examples | `uv run --locked --all-groups python scripts/validate_lab.py --execute` matched stdout for all three registered cells and ran one clean notebook. The selected `python3` kernelspec was within the locked environment. The notebook remains output-free in the repository. |
| Regression suite | The inspected snapshot passed 71 tests and 24 subtests with no reported failure or skip. This is a local execution of the configured suite. |
| Pedagogical boundary | The notebook explains the historical lag, receipt eligibility, and error metric before calling the shared implementation. It interprets the late revision and the three-slot sample at its stated synthetic scope. The case implementations remain in the companion package. The candidate curriculum and null active lesson state keep the artifacts outside manuscript production. |

## Located findings

| ID | Severity | Independent reproduction or disposition |
|---|---|---|
| SYS-01 | Major, resolved | The initial fixture regeneration returned a drift error because the committed timestamp output differed from the canonical writer. After regeneration and checksum reconciliation, the generator reports seven deterministic rows and exits successfully. |
| SYS-02 | Major, resolved | Originally a controlled plotting hook returned without producing files, while a run requested with `--figures` published a completion receipt listing only `results.json`. After revision the same scratch probe rejected the incomplete output and left no run or staging artifacts. A same-ID retry produced `results.json`, PNG and SVG with all three artifact hashes in its receipt. |
| SYS-03 | Minor, resolved | The notebook originally named P06.C04.L04 for MAE. This lesson covers dependence-aware comparison. The revised preparation paragraph names the canonical MAE/RMSE lesson P06.C04.L02. A fresh verification reran the notebook and all three snippets successfully after the change. |

The local checks cover offline execution and classroom examples. Hosted Linux CI execution, provider data access and empirical forecast or trading claims require separate evidence.
