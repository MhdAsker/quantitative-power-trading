# Phase 02 curriculum audit

**Edition** `phase-02-proposal`, 2026-11-28. **Decision** Ready for author review. The progress ledger records zero authorized lessons.

## Baseline and changes

The workspace contained the Phase 0 scaffold: an 11-part outline, chapter-level dependency map, editorial templates, eight skills, a bibliography, a market-rule register, and a Quarto skeleton. Git had no commits and there was no separate Phase 01 record, no `PLANS.md` and no `context/` directory. The brief's governance paths were adapted to the established root layout. The Phase 0 outline was reorganized around all 13 subject blocks. The unreleased `Snn` identifiers had no manuscript files or progress overrides and were replaced by `Lnn` identifiers. [Continuity record](../CONTINUITY.md)

The canonical YAML now drives the lesson inventory, objectives, prerequisite tables, Mermaid graph, case studies and research map. Existing market governance and bibliography remain in place. Source-catalog entries are candidates with explicit verification and access status. [Curriculum](../CURRICULUM.md) · [Research map](../RESEARCH_MAP.md)

## Review findings and disposition

| Finding | Evidence and disposition |
|---|---|
| PA-01 · Major · Capstone prerequisites conflated reading order and technical dependencies | The curriculum reviewer found that the German price capstone required unrelated industrial and battery material and that all four capstones inherited the preceding one. The four capstones now name their own prerequisites. The integrated platform directly depends on all four. |
| PA-02 · Major · Several fields gave repeated generic prompts | Replaced generic application, research and figure prompts with field- and case-specific examples. Refined exercises for key time, scoring, settlement, scheduling and capstone lessons. Many plans still use shared phrasing and have provisional word budgets. The lesson plan gate must turn these into exact example inputs and objective-aligned assessments. |
| TA-01 · Major · Phase 0 validation treated Markdown as canonical and assumed four sections per chapter | Updated the validator to consume canonical YAML and validate the schema, graph and generated views. The manuscript guard rejects activation and artifacts during curriculum design and pending approval. History checks detect overlapping authorizations. |
| TA-02 · Major · Explicit subject trace and high-risk numerical checks needed | Added the 497-subject crosswalk. Spot-checked market timing, discrete expected shortfall, hindsight isolation, reserve settlement, industrial feasibility and counterfactual rebound. Negative checks exercised the schema, graph, coverage and phase guard. |
| RA-01 · Major · Candidate source, version and data gaps | The source catalog documents 13 research families, 57 entries and seven open discovery gaps. It records the EUPHEMIA version ambiguity, availability limits for public historical datasets, and the need for separate battery and industrial records. No source was admitted to the bibliography in Phase 02. |

The independent research lane completed its catalog and evidence-gap review. The independent curriculum and technical reviewers sent findings before their sessions reached usage limits. The managing editor implemented and checked the corrections. Independent re-review of the final version is outstanding.

## Quality gates

| Gate | Result |
|---|---|
| Coverage inventory | 13 parts, 50 chapters and 201 lessons. Compared all 497 subject bullets from the pasted brief with the crosswalk. Each entry matched and has a lesson destination. Depth and assignment quality still require editorial review. |
| Stable hierarchy and dependency integrity | Unique IDs, matching parents, known prerequisite destinations, backward-only edges and acyclic graph. 316 direct edges and 22 named critical ordering assertions. |
| Pedagogical progression | Physical units before storage, costs before merit order, market clocks before features, distributions before quantile forecasting, trees before boosting, neural basics before recurrence and attention, financial loss before CVaR, deterministic optimization before stochastic and asset dispatch. |
| Lesson design | All lessons have objectives, subsection sequence, a worked-case plan and exercises. 166 specify Python snippets and 35 explain the omission. Advanced models require matched, simpler baselines. |
| Research coverage | All 50 chapters identify evidence questions and link to catalog families. Actual claim support, licences, precise effective dates and historical input availability remain lesson-stage gates. |
| Cases | Four progressive tracks and five capstones. Battery storage and industrial flexibility each have four dedicated chapters and 16 lessons, plus earlier foundations and a capstone. |
| Workflow and render | Full validator suite passes with the uncited-bibliography notice. All eight modified skills pass manifest validation. Quarto 1.11.9 renders the front matter and references. |
| Negative validation | Nine in-memory checks reject duplicate IDs, missing fields, cycles, unknown prerequisites, unanchored concepts, missing subject rows, stale views, premature activation and overlapping historical authorizations. |

## Critical assessment

The proposal has a coherent path from power and delivery fundamentals to forecasting and decisions. Its main scope risk is depth. The initial lesson estimates total 260,700–441,200 words. Reserve co-optimization, plant scheduling, probabilistic scenarios, and model architecture families can crowd out interpretation. Keep comparative derivations and one meaningful baseline in the main argument. Use companion material for additional package variants and replicas. Review the proposed word budget before lessons accumulate.

Repetition is most likely in early versus applied storage and industrial material, descriptive versus statistical treatment of price regimes, and basic backtests versus end-to-end asset and production replay. Early lessons introduce physical envelopes, institutions or basic calculations. Later lessons assess distinct techniques such as prospective forecasting, dispatch, settlement, validation or operations. The lesson review should flag any restatement that fails to advance those objectives.

The subject crosswalk and named concept links are planning tools. They do not establish the teaching quality of an exercise or detect every prerequisite implicit in prose. In particular, sample the first use of mathematical notation in market and data chapters, check that new method families retain a credible baseline, and verify that the specialized domain roles can review the selected asset and site examples. A full independent re-review of the final edition remains pending.

## Decisions for the author

1. Approve the 13-part hierarchy, proposed ID scheme and the placement of the trading and tail-risk bridge before optimization.
2. Choose a target book length and which comparisons, architectures or software variants belong in companions.
3. Set the empirical ambition of the five capstones. Confirm permissible fixtures and access to publication vintages, battery awards and activation/settlement records, and validated site constraints, tariffs and meter data. Synthetic teaching cases can proceed under their explicit assumptions once authorized.
4. Resolve the open licensing, exercise-solution, citation and publication choices in the continuity ledger at the stated milestones.

The author can approve the curriculum separately from authorization of its first lesson. The [progress ledger](../PROGRESS.yaml) remains at the approval gate.

## File inventory

- Created the canonical `CURRICULUM.yaml`, `LESSON_SCHEMA.yaml`, and the derived `LEARNING_OBJECTIVES.md`, `DEPENDENCY_GRAPH.mmd`, `CASE_STUDY_MAP.md` and `RESEARCH_MAP.md`. Regenerated `CURRICULUM.md` and `PEDAGOGICAL_DEPENDENCIES.md`.
- Created `TEACHING_METHODOLOGY.md`, `CODE_POLICY.md`, `MATHEMATICAL_STANDARDS.md`, `REVIEW_POLICY.md`, `docs/RESEARCH_SOURCE_CATALOG.md` and this audit.
- Added `templates/lesson-plan.yaml`, `templates/lesson-review.md` and `templates/research-note.md`. Aligned the existing research and evaluation templates with lesson IDs.
- Updated `AGENTS.md`, `BOOK_CHARTER.md`, `CONTINUITY.md`, `CONTRIBUTING.md`, `NOTATION.md`, `PROGRESS.yaml`, `README.md`, `RESEARCH_POLICY.md`, `STYLE_GUIDE.md`, `VALIDATION.md`, `index.qmd` and the eight repository skill manifests.
- Added `scripts/validate_curriculum.py`. Updated shared validation, manuscript and citation checks, and the full validation runner used by CI.
