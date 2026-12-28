# Quantitative Power Trading

Open-source technical textbook infrastructure for **Quantitative Power Trading: Forecasting, Machine Learning and Optimization in European Electricity Markets**.

The author approved curriculum `1.0.0-rc.1` for Phase 08 manuscript production. Start with the [book charter](BOOK_CHARTER.md), [curriculum](CURRICULUM.md) and [progress register](PROGRESS.yaml).

The provisional [research library](research/README.md) and [Phase 05 readiness report](reviews/phase-05/final-editorial-readiness-report.md) support author review. The [publication guide](PUBLICATION_GUIDE.md) describes the separate book and editorial calibration builds.

The [computational laboratory](COMPUTATIONAL_ARCHITECTURE.md) has a [locked environment](ENVIRONMENT.md), a fixture and dataset registry, and a [bounded replay command](EXPERIMENT_POLICY.md) for the five illustrative calibrations. Results and limitations are in the [Phase 06 readiness report](reviews/phase-06/final-computational-readiness-report.md).

The [Phase 07 readiness report](reviews/phase-07/final-manuscript-readiness-report.md) documents the single-lesson workflow and isolated rehearsal. Review the [curriculum approval package](reviews/phase-07/curriculum-approval-package.md) and [first-lesson readiness package](reviews/phase-07/first-lesson-readiness.md) for the two author decisions.

The [contributor workflow](CONTRIBUTING.md) and [validation contract](VALIDATION.md) govern local changes.

## Results and agent handoff

This snapshot reflects the December 28, 2026 closeout. Before starting work, read the [repository instructions](AGENTS.md), then check [PROGRESS.yaml](PROGRESS.yaml) for current authorization and [CONTINUITY.md](CONTINUITY.md) for prior decisions.

| Area | Verified result |
|---|---|
| Curriculum and manuscript | Curriculum `1.0.0-rc.1` is author-approved. It contains 13 parts, 50 chapters and 201 lessons. The author approved the first four lessons, `P01.C01.L01` through `P01.C01.L04`, covering power and energy, metering boundaries, instantaneous balancing, and delivery profiles and flexibility. [Curriculum](CURRICULUM.md) · [Approved manuscript sources](manuscript/chapters/) |
| Editorial and publication | Independent reviews found no blocker for provisional author review of the Phase 05 standards. Quarto produced six calibration HTML pages and a searchable 14-page PDF. The PDF is untagged, and the industrial constraint equation uses horizontal scrolling on narrow screens. [Phase 05 closeout](reviews/phase-05/final-editorial-readiness-report.md#december-closeout) |
| Validation and reproduction | The recheck recorded 101 passing tests and 24 passing subtests. Three registered snippets produced the expected outputs, and one companion notebook ran in a fresh kernel. Repository validation passed with warnings covering 67 uncited bibliography entries and nine undated living sources. [Validation record](reviews/phase-05/final-editorial-readiness-report.md#december-closeout) |
| Research and data | The research library and five synthetic laboratory calibrations are in place. Venue rule verification, data permissions, a contemporary German–Luxembourg forecasting benchmark, and matched storage and industrial observations remain open for the relevant lessons. [Research queue](research/research-queue.yaml) · [Laboratory results](reviews/phase-06/final-computational-readiness-report.md) |

The four Phase 05 **illustrative** examples produced the following results. Their inputs and reproduction instructions are in the [calibration index](editorial/calibration-samples/calibration-review.md).

| Example | Verified result |
|---|---|
| Marginal generation cost | EUR 89 per MWh of electrical output |
| Seasonal persistence | Mean absolute error of EUR 5/MWh across three synthetic targets |
| Battery energy balance | Stored energy returned from 1.45 MWh to its initial 0.50 MWh, with EUR 32.20 in gross energy cash flow |
| Industrial load shifting | Modeled energy charges fell from EUR 112 to EUR 82, while peak import rose from 0.80 MW to 1.30 MW |

**Next manuscript decision.** No lesson is active. The next eligible lesson is `P01.C02.L01` **Thermal conversion and technology**. Its prerequisite, `P01.C01.L04`, is approved. Wait for explicit author authorization before opening the lesson, then use the [lesson-production skill](.agents/skills/lesson-production/SKILL.md) and stop for individual author approval.

**Open editorial decisions.** Formal acceptance of the Phase 05 standards remains pending, alongside the manuscript budget, release metadata, exercise-solution publication policy, and PDF accessibility target. [Author review details](reviews/phase-05/final-editorial-readiness-report.md#december-closeout)

## Local checks

```powershell
python scripts/validate_all.py
quarto render --to html
```

The Python validators use only the standard library. Quarto is required only for rendering.

After updating the canonical `CURRICULUM.yaml`, run `python scripts/validate_curriculum.py --write-views` to rebuild the inventory, objectives, dependencies, case studies and research views.

## Governance

Only the section named by `active_section` in `PROGRESS.yaml` may be changed as manuscript prose. The complete editorial state machine is defined in [BOOK_CHARTER.md](BOOK_CHARTER.md#editorial-workflow) and enforced by `scripts/validate_manuscript.py`.

