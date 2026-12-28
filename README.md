# Quantitative Power Trading

Open-source technical textbook infrastructure for **Quantitative Power Trading: Forecasting, Machine Learning and Optimization in European Electricity Markets**.

The author approved curriculum `1.0.0-rc.1` for Phase 08 manuscript production. Start with the [book charter](BOOK_CHARTER.md), [curriculum](CURRICULUM.md) and [progress register](PROGRESS.yaml).

The provisional [research library](research/README.md) and [Phase 05 readiness report](reviews/phase-05/final-editorial-readiness-report.md) support author review. The [publication guide](PUBLICATION_GUIDE.md) describes the separate book and editorial calibration builds.

The [computational laboratory](COMPUTATIONAL_ARCHITECTURE.md) has a [locked environment](ENVIRONMENT.md), a fixture and dataset registry, and a [bounded replay command](EXPERIMENT_POLICY.md) for the five illustrative calibrations. Results and limitations are in the [Phase 06 readiness report](reviews/phase-06/final-computational-readiness-report.md).

The [Phase 07 readiness report](reviews/phase-07/final-manuscript-readiness-report.md) documents the single-lesson workflow and isolated rehearsal. Review the [curriculum approval package](reviews/phase-07/curriculum-approval-package.md) and [first-lesson readiness package](reviews/phase-07/first-lesson-readiness.md) for the two author decisions.

The [contributor workflow](CONTRIBUTING.md) and [validation contract](VALIDATION.md) govern local changes.

## Local checks

```powershell
python scripts/validate_all.py
quarto render --to html
```

The Python validators use only the standard library. Quarto is required only for rendering.

After updating the canonical `CURRICULUM.yaml`, run `python scripts/validate_curriculum.py --write-views` to rebuild the inventory, objectives, dependencies, case studies and research views.

## Governance

Only the section named by `active_section` in `PROGRESS.yaml` may be changed as manuscript prose. The complete editorial state machine is defined in [BOOK_CHARTER.md](BOOK_CHARTER.md#editorial-workflow) and enforced by `scripts/validate_manuscript.py`.

