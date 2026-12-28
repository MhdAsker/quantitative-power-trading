# Contributing

Manuscript development starts after the author approves the exact curriculum and separately authorizes Phase 08 and one lesson in `PROGRESS.yaml`.

## Contribution sequence

1. Read `AGENTS.md` and the sources of truth it lists.
2. Confirm the section ID and state in `PROGRESS.yaml`.
3. Use the relevant repository skill in `.agents/skills/`.
4. Keep plans, research, and reviews under `editorial/sections/<SECTION-ID>/`.
5. Change manuscript prose only for the one active section.
6. Preserve independent review: an author cannot be the approving reviewer.
7. Run `python scripts/validate_all.py` and `quarto render --to html`.
8. Submit the artifacts for the next editorial gate; do not self-advance to approval.

## Progress records

Use the state, decision and artifact requirements in [Lesson production](LESSON_PRODUCTION.md). Lessons inherit `planned`. Changes to the active lesson require a matching transition and an artifact-backed ledger record.

## Pull-request scope

Prefer one editorial transition per pull request. Include source and data licence implications, validation output, render status, and all unresolved findings. Generated `_book/` output and raw data are not committed.

## Licensing status

Content and code licences are pending human selection. External contributions should not be accepted until that decision is recorded and contributor-facing terms are added.

