# Phase 05 editorial and publication readiness

The report below records the original Phase 05 review. See the [December closeout](#december-closeout) for the current results and author decisions.

Prepared for author review on 2026-12-07. The author authorized Phase 05 as provisional work against curriculum candidate `1.0.0-rc.1`. The candidate has 13 parts, 50 chapters and 201 lessons. Phase 04 materials remain available as provisional evidence. The formal project still awaits curriculum approval, and `active_section` is null. The book has front matter and backmatter. All four calibration samples are separate editorial artifacts. [Progress register](../../PROGRESS.yaml) · [Continuity ledger](../../CONTINUITY.md) · [Phase 04 report](../phase-04/final-research-readiness-report.md)

## What is in place

| Area | Standard and location |
|---|---|
| Authorial voice and organization | A technically precise academic voice, a chapter argument, reasoning-led paragraphs, and stable curriculum IDs with Quarto-generated numbering. [Voice](../../AUTHORIAL_VOICE.md) · [Style](../../STYLE_GUIDE.md) · [Manuscript architecture](../../MANUSCRIPT_ARCHITECTURE.md) |
| Pedagogy and assessment | A flexible progression from problem, intuition and theory to executable examples, evidence and interpretation. Exercises test explicit objectives and have an editorial solution and grading plan. [Teaching methodology](../../TEACHING_METHODOLOGY.md) · [Exercise policy](../../EXERCISE_POLICY.md) |
| Mathematics and examples | Three derivation depths, definitions and units, index and sign conventions, boundary checks, hand-computable examples and independent numerical verification. [Mathematical standards](../../MATHEMATICAL_STANDARDS.md) · [Derivation policy](../../DERIVATION_POLICY.md) · [Worked examples](../../WORKED_EXAMPLE_POLICY.md) |
| Notation and Python | Central notation and terminology, a 38-entry symbol-to-code map, short locally executable Python, captions and prose references, and separation of companion implementations. [Notation](../../NOTATION.md) · [Code map](../../NOTATION_CODE_MAP.yaml) · [Glossary](../../GLOSSARY.md) · [Code policy](../../CODE_POLICY.md) |
| Evidence and research | Verified author-year citations from a central bibliography. Research sits beside the idea it supports. Observations, author interpretation, dated market rules and illustrative examples retain their own evidence basis. [Research review](research-integration-review.md) |
| Battery and industrial cases | Version 0.1.0 fixes illustrative BESS state, efficiencies and equivalent terminal energy, and industrial process service, operating window, site cap and energy price. Each empirical application needs separate governing documents, data and validation. [Case map](../../CASE_STUDY_MAP.md) · [Case parameters](../../CASE_STUDY_CONFIG.yaml) |
| Visual system | Meaningful palettes and redundant visual encodings, units, source and alt text. Tables declare units, comparison basis and unknowns. Shared HTML, TeX and Matplotlib styles provide a consistent presentation. [Figure guide](../../FIGURE_STYLE_GUIDE.md) · [Table guide](../../TABLE_STYLE_GUIDE.md) |
| Review and authorization | A 100-point rubric normalizes genuinely inapplicable criteria and proposes a 90-point threshold. Blocking defects require correction independently of score. The workflow retains one authorized lesson, independent review, a recorded source digest and append-only section history on pull requests. [Review policy](../../REVIEW_POLICY.md) · [Validation contract](../../VALIDATION.md) |

The estimate from the candidate's lesson specifications is 260,700–441,200 words. At an illustrative 400 words per text page, that is about 650–1,100 text-equivalent pages. Actual pagination will depend on equations, tables, figures, listings, answers and front matter. The current estimate is a budgeting range for the author. [Scope and length](../../MANUSCRIPT_ARCHITECTURE.md#scope-and-length)

## Calibration and independent review

| Sample | Verified result |
|---|---|
| Marginal generation cost | Fuel, carbon and variable maintenance sum to 89 EUR per electrical MWh under the illustrative inputs. The example uses a hand calculation, a figure, a table and a sensitivity exercise. |
| Seasonal persistence | The three point forecasts are 54, 55 and 59 EUR/MWh. Their MAE is 5.0 EUR/MWh. The listing rejects an unavailable input before scoring. |
| Battery arbitrage | Stored energy moves from 0.50 to 1.45 and back to 0.50 MWh. Gross energy cash flow is 32.20 EUR under the assumed execution prices and equal terminal inventory. |
| Industrial load shifting | The example maintains one fixed service, lowers modeled variable energy cost from 112 to 82 EUR and raises modeled peak import from 0.80 to 1.30 MW. |

Independent reviewers recalculated the examples and exercises, reopened research sources, checked the code, and reviewed the publication hierarchy. The revisions corrected forecast benchmark attribution, quote and receipt timing, the battery's delivery and inventory interpretation, the industrial procurement boundary, and numerical tolerances. Publication inspection also found issues with shared stylesheet resolution, chapter numbering and long listing lines. See the [calibration index](../../editorial/calibration-samples/calibration-review.md) and [consolidated findings](consolidated-findings.md).

## Publication and verification

The main Quarto book has its own explicit build inputs, separate from the six-page HTML calibration project. The designs share restrained styles, MathJax for HTML, and an A4 KOMA-Script PDF built with LuaLaTeX. Technical numbering, author-year references, accessible chart text in HTML and plotted units can be evaluated in calibration. The current canonical lesson assembly contract is defined in documentation and templates. Its first use with approved content awaits lesson authorization and a reviewed chapter build. [Publication guide](../../PUBLICATION_GUIDE.md)

| Check | Result |
|---|---|
| Repository validation | Passed. Existing warnings cover 68 uncited entries in the main manuscript and nine undated living sources. Calibration citations resolve separately. |
| Regression tests | All 25 passed, including eight new manuscript and publication regression tests. |
| Skill validation | All 36 manifests passed the Codex skill manifest check. Sixteen new skills and the revised continuity review skill cover the 17 requested capabilities. The existing section planning and writing skills route to the new standards. |
| Calibration computations | All three displayed Python listings executed and agreed with independent arithmetic. Boundary probes checked unavailable inputs, inadequate battery capacity, and a tighter site limit. |
| HTML renders | Main book and calibration preview rendered successfully. The independent HTML check covered local links and assets, cross-references, equations, citations, accessible chart text and execution results. [Independent HTML review](publication-independent-check.md) |
| PDF renders | The four-page book and 14-page calibration preview passed rendering and page-by-page visual review after layout fixes. The PDFs are searchable and untagged. [Rendering review](publication-rendering-review.md) |

## Repository changes and author decisions

Added eight templates, authorial and mathematical policies, worked-example and exercise policies, a manuscript architecture, a case configuration, publication and visual standards, and a notation-to-code map. Updated the existing style, teaching, mathematical, notation, glossary, code, continuity, case, review, validation and governance files. The repository also contains new publication validators, regression tests, CI execution of calibration, two Quarto configurations and shared styles, four sample sources, and the independent review records. Four central bibliography entries now store verified journal, volume and page details in separate fields for rendering. The generated case map points to the new fixtures. The curriculum inventory and lesson order remain as reviewed.

The author decisions are curriculum approval, acceptance of the writing and publication standards, the target manuscript budget, author names and verified repository metadata, the exercise solution policy, and the intended public PDF accessibility level. The case configurations remain illustrative pending any empirical data, licence and source decisions. Chapter assembly and publication will first be demonstrated against separately authorized and approved lesson content.

**Recommendation 1. Editorial and publication architecture ready for author approval.** The standards, templates, skills, validators and independently reviewed samples supply a basis for that decision. Formal advancement and lesson authorization remain pending.

## December closeout

The provisional Phase 05 standards are ready for author review. The December 22 recheck used the existing standards and samples. This closeout was recorded on December 28. The author approved curriculum `1.0.0-rc.1` on December 11 and subsequently approved four lessons. The progress register retains those decisions. Formal acceptance of the Phase 05 standards is a separate author decision.

| Verification | Observed result |
|---|---|
| Repository validation | Passed with two existing bibliography warnings covering 67 uncited manuscript entries and nine living sources without publication years. |
| Regression suite | 101 tests and 24 subtests passed. |
| Laboratory execution | Three registered snippets produced the expected outputs and one companion notebook executed in a fresh kernel. |
| Calibration publication | Quarto 1.11.9 rendered six HTML pages and a searchable 14-page LuaLaTeX PDF. The render executed all three calibration listings. |
| Independent editorial, mathematical, domain and computational review | The current samples passed. The reviewers independently checked the prose, calculations, exercises, dependencies, and evidence, including forecast availability, the battery capacity limit and the industrial site cap. [Editorial recheck](recheck-2026-12-22-editorial.md) · [Mathematical, computational and domain recheck](recheck-2026-12-22-domain.md) |
| Publication inspection | The independent inspection checked six HTML pages and 277 local links and assets with no broken links, and examined all 14 PDF pages. At a 420 px viewport the industrial constraint equation requires scrolling within its own container. The PDF is untagged. [Independent publication recheck](recheck-2026-12-28-publication.md) |

The verified examples cover EUR 89/MWh of marginal generation cost, EUR 5/MWh of MAE for three synthetic seasonal persistence forecasts, a battery cycle returning to 0.50 MWh with EUR 32.20 in gross energy cash flow, and illustrative industrial energy charges of EUR 112 before shifting and EUR 82 after shifting. The last example also raises peak import from 0.80 MW to 1.30 MW. [Calibration source and run commands](../../editorial/calibration-samples/calibration-review.md)

The recheck raised minor refinements to the forecast benchmark locator and exercise documentation. The existing curriculum proposals concerning entry-level mathematical expectations and alternative reading paths remain in the change docket. Open research work includes venue rule verification, data permissions, a contemporary German–Luxembourg forecasting benchmark, and matched storage and industrial observations. These affect the relevant future lessons. [Research queue](../../research/research-queue.yaml) · [Continuity ledger](../../CONTINUITY.md)

The remaining author decisions for Phase 05 are acceptance of the editorial standards, the manuscript budget, release metadata, the solution publication policy and the accessibility target for the released PDF. The current preview is available for that review. The progress register records the closeout under `phase_05_provisional_recheck_completed`.
