# Consolidated findings

Reconciled against `phase-02-proposal` on 2026-11-28. Counts describe findings raised and retain their original severity even after correction. The [change register](curriculum-change-register.yaml) records all 43 dispositions with lesson IDs, original designs, proposals, evidence, prerequisites and approval requirements.

| Review | Blocker | Major | Minor | Suggestion | Main finding |
|---|---:|---:|---:|---:|---|
| [A · Markets and trading](market-and-trading-review.md) | 0 | 4 | 3 | 0 | Separate historical zone and product breaks. Connect fundamentals to delivery and settlement. |
| [B · Mathematics and statistics](mathematics-review.md) | 0 | 3 | 2 | 0 | Introduce discrepancy and loss before fitting methods; fix descriptive correlation and blocked resampling sequence. |
| [C · Forecasting and ML](forecasting-review.md) | 1 | 5 | 1 | 0 | Establish and deliberately falsify decision-time information and label eligibility in controlled replay. |
| [D · Optimization and risk](optimization-and-risk-review.md) | 0 | 4 | 2 | 0 | Distinguish termination, feasibility, numerical residual and binding commitments. |
| [E · BESS and industrial flexibility](bess-and-flexibility-review.md) | 0 | 4 | 1 | 1 | Carry asset state and obligations. Tie MW headroom to deliverable energy and compare industrial results at equivalent output. |
| [F · Pedagogy and editing](pedagogical-review.md) | 0 | 5 | 3 | 0 | Fix unnecessary prerequisites and unsupported early mathematics. Manage dense method chapters through companions. |
| [G · Research integrity](research-integrity-review.md) | 0 | 2 | 2 | 0 | Distinguish evidence roles and require versioned rights and information contracts. |
| **Total** | **1** | **27** | **14** | **1** | |

## Blocking criterion and recheck

**C-01** was a publication blocker for the forecast curriculum. P04.C02.L02 now distinguishes observation, delivery, initialization, issuance, publication, receipt, decision, gate and label maturation. P04.C03.L04 specifies eligibility tests. P07.C01.L03 holds scoring rows, model and evaluation protocol fixed while deliberately relaxing the input guard in the synthetic comparison arm. The original forecasting reviewer rechecked the correction and confirmed closure at the lesson-design level. All four tracks now inherit the same availability and label-maturity contract. A lesson-level code and data review will be needed to validate actual results.

## Cross-review decisions

- A-02 and C-02 share one market-outlook case. Readers compare two prospectively observed vintages and carry the resulting physical and commercial exposures into a decision.
- A-03, D-04 and F-01 share a lifecycle artifact. Admission, position limits, fills, nomination, metered delivery, imbalance and signed P&L stay in the same ledger. The optimization and platform lessons consume it.
- B-02 allows a local moving-block intuition example before formal stationarity diagnostics. Its scope is a finite illustration. Inference about coverage and regime stability follows the established prerequisites.
- Forecasting review preferred an explicit stacking link before quantile regression averaging. The editor kept one local introduction to out-of-fold component point forecasts and the required quantile-regression prerequisite. The alternative teaching route through stacking remains useful but optional.
- Forecasting and pedagogy reviewers favoured less package and architecture breadth in main lessons. The brief still requires coverage of these families. The candidate keeps the subject crosswalk and lesson IDs, prioritizes one mechanism per worked lesson and routes deeper variants to linked companion comparisons.
- Applied reviewers want evidence of actual outcomes where a conclusion warrants it, while public vintages, reserve records and site data remain uncertain. Permitted synthetic fixtures support learning and failure tests. A publication claim must stay within the evidence attached to its track.
- The audit brief tests an introductory mathematics entry route. The charter sets a broader quantitative background. F-04 adds an entry check and staged foundations with the formal audience decision reserved for the author.

The managing editor ran the seven-role synthesis and chapter scorecard. Four distinct subagent identities contributed initial independent findings. A/G, B/D and C/E were paired role assignments to accommodate available concurrency. The F reviewer independently confirmed the main sequencing issues and added F-06–F-08. The forecasting/asset and pedagogy reviewers rechecked selected revised fields. Broader academic verification remains part of the later lesson workflow.

See the [chapter scorecard](chapter-scorecard.md), [reader journey](reader-journey.md), and [final audit](final-curriculum-audit.md).
