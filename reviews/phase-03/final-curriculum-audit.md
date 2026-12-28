# Phase 03 final curriculum audit

**Recommendation · Ready for author approval.** Candidate `1.0.0-rc.1` retains a coherent market-to-decision sequence and addresses the initial forecasting protocol blocker at curriculum level. The author decides whether to freeze `1.0.0`.

## Baseline and revised size

| Measure | Phase 02 proposal | Phase 03 candidate |
|---|---:|---:|
| Parts | 13 | 13 |
| Chapters | 50 | 50 |
| Lessons | 201 | 201 |
| Mandatory subject crosswalk entries | 497 | 497 |
| Direct prerequisites | 316 | 337 |
| Earlier/later lesson pairs connected by prerequisites | 17,789 | 17,273 |
| Critical prerequisite assertions | 22 | 31 |
| Registered major concept homes | — | 81 |
| Formal repeated introduction labels converted to reuse | — | 42 |
| Chapter evidence-role entries | — | 300 |
| Competency pathways | — | 8 |

Lessons added, removed, merged, reordered or renamed · **0 in each category**. Stable IDs and lesson order are identical to the Phase 02 baseline. The revised graph adds named, necessary anchors and removes inappropriate gates. Some direct edges deliberately foreground a key antecedent already reachable through a longer path.

## What the audit found

The Phase 02 repository already had a canonical YAML inventory, six generated views, a source catalog, a market register and structural validators. The requested `context/` paths correspond to the repository root. There is no separate `PLANS.md` or Phase 01 handoff. Its prior audit recorded an unfinished independent re-review. Phase 03 strengthened the missing concept ownership, chapter evidence roles, and case acceptance criteria in the existing system. [Phase 02 audit](../phase-02-curriculum-audit.md)

The board recorded **43 findings, including 1 blocker, 27 major, 14 minor and 1 suggestion**. The register preserves individual scope, severity, evidence, proposed changes and remaining approval decisions. [Consolidated findings](consolidated-findings.md) · [Machine-readable changes](curriculum-change-register.yaml)

| Area | Candidate refinement |
|---|---|
| Mathematics | Arithmetic first, then vectors, derivatives, distributions, quantiles, residuals and loss, inference, calibration and decisions. Added local quadratic-form reasoning, explicit loss-to-boosting and loss-to-pinball dependencies, and discrete expected-shortfall ownership. |
| Markets | Record delivery and trade dates and applicable market regime. Treat the German-Austrian geography break separately from the SDAC product break. Keep native price series, indexes, physical versus commercial flows, and BSP versus BRP cash flows distinct. |
| Trading | Build one lifecycle through fundamental outlook, forecast revision, portfolio check, execution, nomination, delivery, imbalance, P&L attribution and risk review. A lower MAE can yield a worse decision. |
| Forecasting | Require task-specific origins and cutoffs, contemporaneous weather ensembles, matched baselines, a controlled hindsight demonstration, label eligibility and dependence-aware evaluation. Give QRA a correct input and objective. |
| Optimization and risk | Separate LP from MILP prerequisites, solver status from feasibility and risk measurement from risk objectives. Preserve locked state and commitments. Keep graduate-level extensions optional for operations. |
| Battery storage | Require SOC carryover, distinct headroom and energy feasibility, shared-history commitments, and separate evidence for technical capability, simulated P&L and reconciled settlement. |
| Industrial flexibility | Keep site metering, tariffs, contract costs, compensation and rebound explicit. Require equivalent production service, quality and deadlines before interpreting a lower bill. |
| Research | All chapters now distinguish theory, seminal work, empirical evidence, contemporary work, official market documentation and open questions. Classify candidates and gaps. Apply one manifest contract for all capstones. |

The audit checked the SDAC 2025 transition using the joint release, the separate 2018 capacity/zone change using Bundesnetzagentur's decision and annex, the benchmark's dated scope and baselines in the primary forecasting paper, and original methods for scoring and numerical optimization. The market register lists further governing-document checks for individual applications. [SDAC release](https://www.epexspot.com/sites/default/files/download_center_files/SDAC%20PR%20-%2015-Minute%20MTU%20in%20SDAC%20-%20implemented.pdf) · [Bundesnetzagentur BK6-18-059](https://bundesnetzagentur.de/DE/Beschlusskammern/1_GZ/BK6-GZ/2018/BK6-18-059/BK6-18-059_beschluss_vom_13_07_2018.pdf?__blob=publicationFile&v=1) · [Lago et al., 2021](https://doi.org/10.1016/j.apenergy.2021.116983) · [Gneiting and Raftery, 2007](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) · [Boyd and Vandenberghe](https://web.stanford.edu/~boyd/cvxbook/)

## Reader journey and critical assessment

The [reader journey](reader-journey.md) walks all 201 planned lessons and records named entry concepts, the reason to proceed, mathematical treatment, example and code plans, key limits and downstream competency. The [chapter scorecard](chapter-scorecard.md) applies the specified 100-point rubric at all 50 chapters. Scores assess plans and do not stand in for measured learning, runnable examples or evidence review.

The revised main path supports the core outcome of explaining fundamentals, making forecasts and selecting feasible and auditable decisions. The initial P&L attribution dead branch now feeds the operations path. Two terminal enrichment lessons remain intentionally optional, P07.C03.L04 and P10.C04.L02, alongside the terminal platform capstone. Their assessments are locally useful.

The largest residual scope pressure is still 260,700–441,200 words with the existing estimates. Tighten depth before drafting dense chapters. Repeated opening prompts remain likely to produce generic prose unless each lesson plan connects a specific reader action, failure case and observed competency. The graph retains a substantial prerequisite chain, so a full alternate-entry design would require a separate review. The capstones' code entries specify future fixtures. Their empirical ambition depends on access to dated vintages, asset awards and settlement records, and site process and tariff data.

## Structural and independent verification

- `python scripts/validate_curriculum.py --write-views` regenerated eight views. All matched the canonical candidate afterward.
- `python -m unittest discover -s tests -v` passed 10 tests, including mutations for schema, graph, concept ownership, references, research, version/state and stale views.
- `python scripts/validate_all.py` passed. The bibliography reported eight entries with no current manuscript citations.
- Quarto 1.11.9 rendered HTML front matter and references. The manuscript directory has zero lesson files.
- Independent rechecks confirmed C-01, C-05 and E-02 at design level. The pedagogical peer rechecked the arithmetic entry, LP/MILP dependency, interval sequence and local LEAR comparison. Specific remaining inconsistencies in structured fields were corrected.

## Author decisions before freeze

1. Approve the 13-part structure, stable IDs and candidate for release as `1.0.0`. Confirm the entry-audience promise and a realistic book-length/companion boundary.
2. Set capstone evidence ambition. Decide whether to pursue appropriately licensed vintages, awards and approved site records or prioritize synthetic, explicitly bounded demonstrations.
3. Confirm deferred research-library scope and the proposal process after approval. A changed curriculum requires educational rationale, dependency and continuity analysis, author approval and a version update.

## Files

- Created the seven specialist reports, consolidated findings, change register, scorecard, generated reader journey and this audit under `reviews/phase-03/`.
- Added `CONCEPT_REGISTRY.yaml`, generated `COMPETENCY_MAP.md` and `tests/test_curriculum.py`.
- Revised canonical `CURRICULUM.yaml` and regenerated `CURRICULUM.md`, `LEARNING_OBJECTIVES.md`, `PEDAGOGICAL_DEPENDENCIES.md`, `DEPENDENCY_GRAPH.mmd`, `CASE_STUDY_MAP.md` and `RESEARCH_MAP.md`.
- Updated the curriculum and manuscript validators, CI, `PROGRESS.yaml`, `MARKET_RULES.md`, `RESEARCH_POLICY.md`, `GLOSSARY.md`, repository governance, README and Quarto front matter.

The ledger records an unfrozen candidate and zero authorized lessons. Phase 03 ends at human review.
