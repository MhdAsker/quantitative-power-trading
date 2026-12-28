# Continuity ledger

This ledger preserves decisions that affect multiple sections. It is not a progress tracker; use `PROGRESS.yaml` for section state.

## Current global decisions

| ID | Decision | Rationale | Affected scope | Recorded |
|---|---|---|---|---|
| CON-001 | Germany and DE-LU are the primary worked market; European coupling is always the surrounding system. | Prevents both German isolation and unmanageably broad country-by-country coverage. | Entire book | 2026-11-28 |
| CON-002 | Store computational timestamps in UTC and display market time with explicit `Europe/Berlin` semantics. | Avoids DST ambiguity while preserving market-facing interpretation. | Data, forecasts, trading, production | 2026-11-28 |
| CON-003 | Distinguish issue time `\tau` from delivery time `t`. | Prevents leakage and clarifies multi-horizon decisions. | All quantitative parts | 2026-11-28 |
| CON-004 | Treat forecasts as inputs to decisions, and evaluate both statistical quality and decision value. | Integrates the forecasting and optimization halves of the book. | P05–P13 | 2026-11-28 |
| CON-005 | Quarto HTML is the continuous integration render target; PDF is a configured release target. | HTML has fewer external dependencies; PDF quality remains a release concern. | Build system | 2026-11-28 |
| CON-006 | Market-rule prose must reference a dated rule-register entry or create one. | Makes temporal validity reviewable. | Wherever rule-specific claims appear | 2026-11-28 |
| CON-007 | The Phase 02 proposal introduces `Pnn.Cnn.Lnn` lesson IDs. | Phase 0 IDs described another hierarchy and had no approved prose, overrides, or lesson artifacts. This is a one-time pre-approval migration. | Governance and editorial tooling | 2026-11-28 |
| CON-008 | Introduce trading ledgers, financial loss and tail risk in P09. Develop optimization in P10, then apply it in P11–P13. | CVaR optimization requires both the loss definition and tail-risk measurement. | P08–P13 | 2026-11-28 |
| CON-009 | Phase 03 proposes `1.0.0-rc.1` with Phase 02 lesson order and IDs. | The audit refined prerequisite edges, concept owners, market-era boundaries and assessed handoffs within the existing structure. Author approval is pending. | Curriculum | 2026-11-28 |
| CON-010 | Phase 04 research artifacts map provisionally to candidate `1.0.0-rc.1`. | The Phase 04 brief calls for provisional mappings if approval is pending. Formal phase advancement and lesson authorization remain governed by the ledger and author approval. | Research library | 2026-12-01 |
| CON-011 | The author selected provisional Phase 05 preparation against `1.0.0-rc.1`. | The editorial standards and calibration samples can be prepared while curriculum approval is pending. The book and calibration preview have separate render sequences. | Editorial standards and publication | 2026-12-02 |
| CON-012 | The author authorized provisional Phase 06 computational work against candidate `1.0.0-rc.1`. | Synthetic experiments and companion fixtures validate the infrastructure while curriculum approval remains pending. They carry no lesson approval. | Companion, data and experiments | 2026-12-07 |
| CON-013 | Starting in Phase 08 each production prompt covers one authorized lesson. | The writer submits that lesson after independent reviews and revision, then stops for separate author approval. Further lesson work requires its own prompt. | Manuscript governance | 2026-12-07 |
| CON-014 | The author authorized provisional Phase 07 orchestration against candidate `1.0.0-rc.1`. | The scoping plan grants bounded research permission, final plan approval follows independent evidence review, and final editing precedes the reviewed fingerprint. The Phase 05 rubric is authoritative in `REVIEW_POLICY.md`. The rehearsal exercised authorization, revision and the author-review stop in isolation. | [Production workflow](LESSON_PRODUCTION.md) · [Phase 07 readiness](reviews/phase-07/final-manuscript-readiness-report.md) | 2026-12-11 |
| CON-015 | The author approved the identified `1.0.0-rc.1` curriculum and separately authorized Phase 08 for `P01.C01.L01`. | The [progress register](PROGRESS.yaml) pins the approved curriculum fingerprint and the first lesson authorization. The subsequent lesson requires the first lesson's individual approval and separate authorization. | Curriculum and first lesson | 2026-12-11 |
| CON-016 | The author requested sequential Phase 09 production of `P01.C01.L02` through `P01.C01.L04` and preserved the approval gate for the previous lesson. | `P01.C01.L01` remains in author review. Its manuscript fingerprint matches the reviewed revision, and its findings are resolved. Phase 09 has no drafted lessons or established reader knowledge. | [Progress register](PROGRESS.yaml) · [First lesson author review](editorial/sections/P01.C01.L01/readiness.md) | 2026-12-11 |
| CON-017 | The author approved the exact reviewed revision of `P01.C01.L01`. | Its unit and measurement-point conventions are established reader knowledge. The approval opens the first lesson in the previously authorized Phase 09 batch. | [Approved lesson handoff](editorial/sections/P01.C01.L01/handoff.md) | 2026-12-11 |
| CON-018 | Phase 09 delivered three sequential lessons for individual author review. | Technical rechecks and the combined continuity audit passed. The sequence develops meter boundaries, signed power mismatch, and then delivery profiles and achievable shifts. The progress register retains the exact reviewed revisions in author review. | [Metering boundaries](editorial/sections/P01.C01.L02/readiness.md) · [Frequency](editorial/sections/P01.C01.L03/readiness.md) · [Delivery profiles](editorial/sections/P01.C01.L04/readiness.md) · [Combined audit](editorial/sections/P01.C01.L04/continuity-audit.md) | 2026-12-20 |
| CON-019 | The author approved the three reviewed Phase 09 lessons and requested a PDF of the manuscript to date. | The progress register binds the approval for each lesson to its reviewed fingerprint. The chapter now establishes units, metering boundaries, instantaneous balancing and delivery profiles. | [Metering handoff](editorial/sections/P01.C01.L02/handoff.md) · [Frequency handoff](editorial/sections/P01.C01.L03/handoff.md) · [Delivery-profile handoff](editorial/sections/P01.C01.L04/handoff.md) | 2026-12-20 |
| CON-020 | Phase 05 standards and calibration samples were independently rechecked for provisional author review. | Separate author acceptance of the editorial standards is pending. The curriculum and the four recorded lesson approvals retain their existing status. | [Editorial readiness report](reviews/phase-05/final-editorial-readiness-report.md#december-closeout) | 2026-12-28 |

## Recurring examples

The [case-study map](CASE_STUDY_MAP.md) proposes four tracks. Parameters, sites, fixtures and providers still require lesson-level evidence and rights checks.

## Cross-section obligations

- A concept first introduced in one section must be linked from later uses by section ID.
- A notation change requires updates to `NOTATION.md` and all authorized plans before prose changes.
- A glossary definition may be shortened in prose but not contradicted.
- Historical backtests must select rule-register entries by delivery date, not by current rules.
- Any synthetic dataset must be labeled at every first point of presentation and may not be used for empirical market conclusions.

## Open continuity questions

| ID | Decision needed | Default pending approval | Deadline |
|---|---|---|---|
| OPEN-001 | Primary implementation language | Python for code examples; mathematical content remains language-neutral. | Before first executable section |
| OPEN-002 | Citation style | Chicago author-date via Quarto default citeproc. | Before first prose approval |
| OPEN-003 | PDF engine | KOMA-Script/LaTeX configured; assess Typst when release design begins. | Before first release candidate |
| OPEN-004 | Case datasets, battery and industrial settings | Start with synthetic fixtures. Select empirical datasets and asset or site evidence after access and licence review. | Before an empirical lesson uses them |
| OPEN-005 | Exercise solution policy | End-of-section questions in book; full solutions location undecided. | Before first exercise set |
| OPEN-006 | Data redistribution model | Prefer download/build scripts and tiny permitted fixtures; decide per source licence. | Before first empirical example |
| OPEN-007 | Open-source licences | Select compatible licences for prose/media and code; do not assume one licence covers both. | Before accepting external contributions |
| OPEN-008 | Named authorship and citation metadata | No placeholder author names; populate only after governance decision. | Before first public release |
| OPEN-009 | Entry audience and length | Use the entry self-check and Part V on-ramp with the charter audience and the current architecture. Decide whether introductory mathematics alone should become a formal audience promise and set a page or word budget. | Before freezing the curriculum |
| OPEN-010 | Formal acceptance of Phase 05 standards | Provisional preparation was authorized in CON-011 and rechecked in CON-020. The author’s decision on the Phase 05 standards is separate from the curriculum approval in CON-015. | At Phase 05 author review |

## Handoff protocol

At the end of each approved section, add a compact handoff recording: concepts established, notation added, data artifacts created, rule versions used, promises made to later sections, and unresolved issues. The continuity reviewer verifies the next section against that handoff before authorization.

