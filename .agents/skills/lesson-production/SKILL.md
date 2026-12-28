---
name: lesson-production
description: Coordinate one explicitly authorized textbook lesson from preflight through independent review and author handoff. Also route targeted revision, approval recording and progress inspection.
---

# Lesson Production

Read `AGENTS.md`, `PROGRESS.yaml` and `LESSON_PRODUCTION.md`. Classify the request as execute, targeted revision, author approval, progress inspection or coherence audit. Use `python scripts/lesson_workflow.py --inspect` to locate the active lesson and next candidate. Execution needs a recorded author decision for the approved curriculum and a separate decision authorizing Phase 08 and one lesson. Resolve an explicitly authorized “next lesson” to its stable ID. A candidate, pending draft or prior approval does not authorize an additional lesson.

For execution, run `python scripts/lesson_workflow.py --lesson <ID>` and the repository validators before drafting. Load only the lesson specification, approved prerequisite handoffs, concept ownership and relevant evidence and notation. Use the existing continuation record to resume. Verify its exact paths and record progress only after each stage's artifact exists. If the current stage or evidence blocks work, keep the same lesson and report the particular condition.

1. Use `section-planning` for a scoping plan, then `source-research` and independent evidence review. Complete and approve the plan using confirmed sources. Record the draft basis before any manuscript prose changes.
2. Verify quantitative preparation with `numerical-example-verification`, `mathematical-derivation-review` and applicable laboratory skills. Use `section-writing` only for the active manuscript path in drafting or revising.
3. Use `REVIEW_ROUTING.yaml` and `REVIEW_POLICY.md` to assign applicable specialists. Give each independent reviewer a bounded evidence packet and the current fingerprint. Preserve findings. Revise, then recheck material changes with the affected reviewers. `final-editing` finishes in revising before the revision is locked.
4. Run validators, applicable tests and `publication-rendering`. Inspect the actual lesson and record the commands and outcomes. Store the reviewed revision, findings and readiness report. Move only this lesson to `ready_for_approval`, present the author package and stop.

Use the same artifacts for targeted revisions. An approval request must explicitly approve the current reviewed fingerprint. Record the author's decision and handoff, clear the active lesson and stop. Progress inspection and chapter or part coherence audits may list candidates, defects and change proposals without opening a lesson. Publication and batch writing have separate author gates.
