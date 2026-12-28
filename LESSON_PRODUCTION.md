# One-lesson production workflow

Use the [lesson-production skill](.agents/skills/lesson-production/SKILL.md) as the manuscript entry point from Phase 08 onward. The [constitution](AGENTS.md), [charter](BOOK_CHARTER.md), [progress register](PROGRESS.yaml) and [curriculum](CURRICULUM.yaml) govern the scope. The managing editor reads the active lesson and dispatches bounded tasks. The human author decides whether the curriculum, lesson authorization, exact reviewed revision and publication may proceed.

## Permission and order

1. Read the actual ledger and run the read-only workflow guard. Match the approval record to the exact curriculum version and normalized SHA-256. A successful check establishes file identity. The human decision itself must come from the author.
2. Verify Phase 08 has been authorized. Select the first eligible lesson in canonical order and require every declared prerequisite to be approved. A blocked or awaiting-approval active lesson retains the slot. An explicit reopening request may authorize an earlier approved lesson for revision and review without advancing the sequence.
3. Confirm that the prompt authorizes exactly the selected lesson and that no other lesson is in progress. Record the author's stable identity, decision reference and date. A generic progress request grants no manuscript permissions.
4. Restrict changes to that lesson, its plan, evidence, reviews, necessary companion artifacts, and the relevant ledger entries. An approved lesson, curriculum entry, shared definition, case assumption, research conclusion, past experiment or publication policy requires separate authorization for a substantive change.

```console
python scripts/lesson_workflow.py --lesson P01.C01.L01
```

Keep the curriculum approval in `project.curriculum_approval`, with `author_id`, `decision_ref`, `date`, `version` and `curriculum_sha256`. Record the separate Phase 08 decision in `project.production_authorization` with `author_id`, `decision_ref` and `date`. If that decision specifically names the first lesson, its lesson authorization event may cite the same decision. Keep each lesson authorization and approval in the respective transition event as `author_decision`. Lesson approval records the `manuscript_sha256` approved by the author. A reviewer's pass, a digest match and an infrastructure decision each leave lesson approval pending.

An explicit sequential batch decision can authorize consecutive lessons in `project.batch_authorization`. Each lesson completes the usual technical gates before the editor moves its reviewed revision to `batch_review`, which releases the single editable slot. Later lessons in that same batch may build on the reviewed predecessors in a private preview. Record individual author approvals in dependency order. A lesson held in author review supplies no approved handoff or public chapter input.

## States and evidence

The table maps the production stages to the existing lowercase states. Intermediate checks go in the lesson artifacts. Keep one current state in [PROGRESS.yaml](PROGRESS.yaml).

| State | Work and evidence required to advance |
|---|---|
| `planned` | Confirm the exact ordered curriculum entry and prerequisite approvals. Await the author's authorization. Planning outside the active slot may identify scope and evidence gaps. |
| `authorized` | Verify the separate lesson decision, define permitted files and assemble focused context. Record the scoping draft in `plan.yaml` and the managing editor's permission to research its bounded questions. |
| `researching` | Retrieve required sources and complete the claim-to-evidence packet. Record exact passages, version, temporal applicability, rights and gaps. Defer a claim only where the objectives still stand without it. |
| `research_review` | An independent reviewer checks the packet. Complete the pedagogical plan from the supported evidence, with theory, derivation depth, examples, calculations, optional code and figures, exercises and applicability of reviews. A rejected packet returns to `researching`. |
| `ready_to_draft` | Approve the scoped plan and reviewed packet. Freeze their content fingerprints and identities in `draft_basis`. Check worked arithmetic, physical feasibility and testable companion outputs before substantive drafting. |
| `drafting` | Develop the one manuscript lesson through mechanism, formulation, derivation, example, computation and interpretation as appropriate. Submit the exact draft to the selected independent routes. |
| `in_review` | Specialists independently inspect the same draft and record findings with locations and supporting checks. The managing editor combines duplicates and preserves disagreements. Initial reviewers leave the manuscript unchanged. |
| `revising` | The writer addresses substantive findings. Recheck dependent quantities, claims, code and figures. Route material corrections back through `in_review`. Final editing occurs in this state before the last reviewed fingerprint. Execute applicable tests, create and inspect an isolated publication preview, then assemble the author package. |
| `ready_for_approval` | Record the final reviewed revision and completion of the applicable gates. Present the actual source and preview for author review. Stop. Further edits require return to `revising` with proportionate rechecks and a new preview. |
| `approved` | Record this state only on a separate explicit author prompt approving the exact reviewed revision. Write the approved handoff and clear the active slot. Stop. Publishing requires its own separate authorization. |
| `blocked` | Preserve the active slot and record the precise failure, valid prior work and earliest stage safe to resume. Use the existing allowed transition graph. Leave scope, prerequisite and rights decisions to the author where needed. |
| `retired` | Terminal state with an editorial decision recorded. Retirement is not proof that a prerequisite was taught. Resolve dependent curriculum requirements separately. |

Research permission in the initial `research_scope` field of the plan grants access to the authorized questions. The final plan approval references the reviewed evidence and precedes drafting. A draft can mention a later concept briefly for motivation while its definition, derivation and implementation remain in its owner lesson. If a necessary prerequisite is absent, record a curriculum change proposal and affected lesson IDs. [Concept registry](CONCEPT_REGISTRY.yaml) · [Dependency map](PEDAGOGICAL_DEPENDENCIES.md) · [Continuity ledger](CONTINUITY.md)

## Assignments and artifacts

The managing editor sets the task boundaries and coordinates the planner, research specialist and writer. Give each specialist the exact lesson specification, prerequisite handoffs, relevant glossary and notation, case assumptions, scoped evidence, applicable market rules, and the assigned artifact version. Reuse the repository's skills for each task. Use [review routing](REVIEW_ROUTING.yaml) and [review policy](REVIEW_POLICY.md) to choose independent reviewers. A qualified reviewer can cover several roles and signs each role's actual checks separately.

Use `editorial/sections/<LESSON-ID>/` for the following paths. The actual manuscript location is recorded separately in the progress register.

| Path | Function |
|---|---|
| `plan.yaml` | Scoping draft and final pedagogical plan. Record plan approval, curriculum fingerprint, review routing reasons and the intended manuscript budget. [Template](templates/lesson-plan.yaml) |
| `research-packet.md` | Claim classifications, exact locators, rules and dates, evidence scope, gaps and independent packet review. [Template](templates/RESEARCH_PACKET.md) |
| Individual reviewer reports and `findings.yaml` | Preserve original findings and consolidations. Record resolution through independent rechecks. [Individual report](templates/lesson-review.md) · [Ledger template](templates/lesson-findings.yaml) |
| `continuation.md` | Stage, preserved artifacts, failed and completed checks, outstanding blockers, and exact next action for the same lesson. [Template](templates/lesson-continuation.md) |
| `readiness.md` | Actual manuscript, inspected preview and companion paths, review dispositions, validation, limitations, and author options. [Template](templates/lesson-readiness.md) |
| `handoff.md` | Approved reader knowledge and scoped follow-on obligations after the author decides. [Template](templates/lesson-handoff.md) |

The concise `draft_basis` record identifies plan and packet digests, plan approver, researcher and independent research reviewer. The `reviewed_revision` record identifies manuscript, plan and packet digests, the findings and readiness paths, applicable routing tags and individual reviewer receipts. Each receipt names the role, reviewer, signed report path, actual verdict and reviewed manuscript fingerprint. Use normalized UTF-8 SHA-256 with CRLF and CR converted to LF. Record checks against the actual submitted files. If prose, equations, figures, executable code, assumptions or evidence change materially, rerun affected checks and obtain independent re-review before presenting that version.

Use the [private lesson preview](PUBLICATION_GUIDE.md#build-and-inspect) for the author handoff. Separately run the root book render as a publication-regression check. Record the inspected private chapter URL, resolved assets and any unavailable output formats in `readiness.md`.

## Failure recovery and change history

Use the current ledger and last continuation artifact to resume. Confirm fingerprints against the edits already present. Preserve the plan, evidence, calculations and substantive findings that remain valid. Record failed operations and their consequences, then retry a recoverable operation within the same lesson. Resume the stage recorded before blocking or return to research. On returning to research after drafting, preserve the draft read-only under its `suspended_manuscript` fingerprint until drafting resumes. Reopened lessons need drafting, review and revision within the current authorization cycle. Resolve defects at their source. When repeated targeted revisions leave the same material issue unresolved, record its cause, the attempted corrections and the decision still needed.

Keep transition history append-only. Prefer one lesson-focused Git review with coherent changes grouped by research, computation, prose, review and author decision as appropriate. If Git has no commit available, use exact file fingerprints. Record an authorized correction to earlier prose in a separate revision proposal with affected lesson IDs, source, effect on dependencies and required re-review. Pushing, merging, publishing and releasing each require the applicable permission. Preserve rights boundaries for all shared artifacts.

After a whole chapter has individually approved lessons, audit the combined objectives, progression, example consistency, exercises, evidence, omissions, duplication, references and narrative. After a whole part, audit competencies, dependency readiness, quantitative progression, and movement into markets, forecasts, BESS and industrial flexibility. Record defects and proposals separately. These audits grant no lesson or publication authorization.

## Author commands

Each command uses the same skill and ledger.

| Command | Prompt |
|---|---|
| Execute next lesson | “Execute the next approved lesson using the established lesson-production workflow. Complete research, planning, writing, mathematical verification, code testing, independent reviews, revision and rendering. Stop for author approval.” This invokes the production pipeline for an explicitly authorized eligible ID. |
| Revise current lesson | “Revise the current lesson according to my feedback. Preserve the approved curriculum, revalidate affected mathematics, code and citations, repeat the relevant reviews, and stop for author approval.” |
| Approve current lesson | “Approve the reviewed version of the current lesson. Update the progress register and continuity ledger. Do not begin the next lesson.” Match the exact reviewed fingerprint. |
| Inspect progress | “Report current manuscript progress, approved lessons, unresolved findings, research blockers and the next eligible lesson. Do not write new content.” |
| Audit completed chapter | “Audit the completed chapter for scientific correctness, mathematical progression, continuity, duplication, research quality and educational coherence. Report proposed corrections without silently modifying approved lessons.” |

A rehearsal can exercise these guards in a scratch namespace with existing calibration artifacts. Keep any simulated ledger, decisions and lesson IDs in scratch. The real curriculum, manuscript, and progress register remain authoritative.
