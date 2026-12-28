# Repository constitution

## Mission

Develop a research-driven, open-source technical textbook titled *Quantitative Power Trading: Forecasting, Machine Learning and Optimization in European Electricity Markets*, with Germany and the interconnected European market as the primary geographical scope.

The book must build a coherent argument from power-system physics through market design, data engineering, forecasting, optimization, trading, risk, and production systems. It is neither a tutorial anthology nor promotional content.

## Constitutional rules

1. **One section only.** Manuscript prose may be created or materially changed only for the single `active_section` in `PROGRESS.yaml`. If it is `null`, no substantive section writing is authorized.
2. **State before work.** Do not start a stage unless the progress state permits it. Update the state only after its required artifact and checks exist.
3. **Independent review.** The reviewer of a section must not be its author. Record stable human or agent identifiers in `PROGRESS.yaml`; an unreviewed section cannot be approved.
4. **Evidence before prose.** A section needs an approved plan and research packet before drafting. Factual, empirical, institutional, and time-sensitive claims need traceable sources.
5. **No invented evidence.** Never fabricate citations, page numbers, quotations, datasets, rules, results, code output, or empirical findings. Mark unresolved evidence as a gap and stop the claim from entering approved prose.
6. **Primary authority for rules.** Use legislation, regulators, TSOs, NEMOs/exchanges, ENTSO-E, ACER, and official market documentation for market mechanics. Secondary literature may interpret but not silently replace governing sources.
7. **Temporal precision.** Market rules and product specifications require jurisdiction, venue, effective date, source version, and verification date. Consult `MARKET_RULES.md` and re-verify stale entries.
8. **Reproducible quantities.** Numerical results must be reproducible from committed code and permitted data, or explicitly identified as sourced examples. No hand-edited outputs presented as computed results.
9. **Canonical language.** Follow `STYLE_GUIDE.md`, `NOTATION.md`, and `GLOSSARY.md`. New notation or terminology must be reconciled centrally before approval.
10. **Pedagogical continuity.** Do not rely on concepts not introduced or listed as prerequisites in `PEDAGOGICAL_DEPENDENCIES.md`. Forward references must be explicit and nonessential.
11. **Privacy and relevance.** Personal CV material, private credentials, proprietary trading records, and personal data are not book content.
12. **Phase boundaries.** Phases 04–07 may prepare provisional infrastructure under explicit author instructions. Manuscript development requires exact curriculum approval and separate Phase 08 and lesson authorization. Only an explicit author decision approves a reviewed lesson.

## Sources of truth

Read these before book work, in this order:

1. `AGENTS.md` — non-negotiable repository rules.
2. `BOOK_CHARTER.md` — scope, audience, workflow, and approval gates.
3. `PROGRESS.yaml` — current authorization and section states.
4. `CURRICULUM.yaml` and `LESSON_SCHEMA.yaml` — canonical lesson inventory and contract. Read `CURRICULUM.md`, `LEARNING_OBJECTIVES.md` and `PEDAGOGICAL_DEPENDENCIES.md` as generated views.
5. `RESEARCH_POLICY.md` and `MARKET_RULES.md` — evidence and temporal rules.
6. `STYLE_GUIDE.md`, `NOTATION.md`, `GLOSSARY.md`, and `CONTINUITY.md` — manuscript consistency.
7. `TEACHING_METHODOLOGY.md`, `CODE_POLICY.md`, `MATHEMATICAL_STANDARDS.md`, and `REVIEW_POLICY.md` — lesson design and review. `CASE_STUDY_MAP.md` and `RESEARCH_MAP.md` guide case continuity and evidence discovery.

If two documents conflict, the earlier item wins. Do not silently resolve a material conflict; record it in `CONTINUITY.md` and request editorial judgment.

## Authorized section workflow

The allowed state sequence is:

`planned -> authorized -> researching -> research_review -> ready_to_draft -> drafting -> in_review -> revising -> ready_for_approval -> approved`

`blocked` may be entered from any in-flight state with a reason. `retired` is terminal and requires an editorial note. A rejected review returns the section to `researching`, `drafting`, or `revising` as specified in the review report.

Only one section may occupy an in-flight state. Planning may be prepared for future sections, but authorization and manuscript drafting are serial. Approval requires all review gates in `BOOK_CHARTER.md`.

## Working rules

- Preserve unrelated changes and never overwrite another contributor's work.
- A workflow section is one curriculum lesson. Use the lesson ID from `CURRICULUM.yaml` for the existing `active_section` and `section_overrides` keys.
- Put manuscript files under `manuscript/chapters/` and name them `<section-id-lowercase>-<slug>.qmd`.
- Put plans, evidence packets, and review reports under `editorial/sections/<SECTION-ID>/`.
- Use `templates/lesson-plan.yaml`, `templates/research-note.md` and `templates/lesson-review.md` for lesson work.
- Update curriculum views with `python scripts/validate_curriculum.py --write-views` after canonical edits. Ask independent reviewers to assess applicable dimensions under `REVIEW_POLICY.md`.
- Use `CONCEPT_REGISTRY.yaml` for formal concept ownership and `COMPETENCY_MAP.md` for assessed handoffs. After curriculum approval, log architecture changes with rationale, dependency and continuity impact, author approval and a version update. Record new-topic ideas as deferred proposals.
- Use Pandoc citation syntax and keys from `references/references.bib`.
- Use `research/README.md`, `CITATION_POLICY.md`, `EVIDENCE_POLICY.md` and `DATA_LICENSING_POLICY.md` to admit sources and claims. Treat mappings to a curriculum candidate as provisional.
- Apply `MANUSCRIPT_ARCHITECTURE.md` and `AUTHORIAL_VOICE.md` for the writing contract. Keep permitted calibration samples under `editorial/calibration-samples/`, with their own identifiers and project configuration. The author authorized provisional Phase 05 preparation under CON-011.
- Use `COMPUTATIONAL_ARCHITECTURE.md`, `DATA_POLICY.md`, `FORECAST_PROTOCOL.md` and `EXPERIMENT_POLICY.md` for laboratory work. Phase 06 authorization covers provisional infrastructure and synthetic calibration under CON-012.
- Starting in Phase 08, a manuscript production prompt applies to exactly one authorized lesson. Complete that lesson's research, writing, review, revision and rendering, present it for author approval, and stop. A new lesson requires a separate prompt and authorization. Batch writing requires separate explicit authorization.
- Use `lesson-production` as the single production entry point. Follow [LESSON_PRODUCTION.md](LESSON_PRODUCTION.md) for state and recovery and [REVIEW_ROUTING.yaml](REVIEW_ROUTING.yaml) for specialist assignments.
- On lesson approval, record the manuscript path and normalized textual SHA-256 in the approval event. A later substantive edit requires the charter's reopen and review workflow.
- Keep executable examples deterministic, labeled, bounded in runtime, and free of network or credential dependencies during CI.
- Run `python scripts/validate_all.py` and `quarto render --to html` before proposing approval.
- Use the repository skills in `.agents/skills/` for their named stages.

## Definition of done for a section

A section is done only when its plan and evidence packet are approved, the prose satisfies its learning objectives, citations resolve, mathematics and code pass review where applicable, market claims pass freshness review where applicable, continuity review passes, an independent reviewer recommends approval, all findings are resolved, validation and render succeed, and the editor records `approved` in `PROGRESS.yaml`.

