# Validation contract

The validation suite is a gate, not proof of scholarly correctness. Independent review remains mandatory.

## Commands

| Command | Enforced rules |
|---|---|
| `python scripts/validate_curriculum.py` | Checks lesson schema, ID and parent integrity, prerequisite order, cycles, declared concept anchors, subject crosswalk, research families, tracks, capstones and generated view freshness. |
| `python scripts/validate_curriculum.py --write-views` | Regenerates the eight views after canonical YAML and the concept registry pass structural checks. |
| `uv run --locked --all-groups python -m pytest -q` | Runs scientific and editorial regression cases, including exact clocks, storage, solver and zero-price checks. |
| `python scripts/validate_manuscript.py` | Required infrastructure; complete ordered curriculum; valid progress states; at most one in-flight section; active-section match; author/reviewer separation; approval gates; file authorization; no placeholders in approved prose. |
| `python scripts/validate_citations.py` | Unique canonical BibTeX keys; minimum metadata and persistent locator; every manuscript citation resolves; placeholder metadata rejected. |
| `python scripts/validate_code.py` | Python syntax; executable-cell labels; label uniqueness; Python-cell syntax; no likely hard-coded secrets or machine-specific paths; network-dependent cells warned. |
| `python scripts/validate_cross_references.py` | Stable target existence and uniqueness within the book or calibration preview, including equation references and resolvable local links. |
| `python scripts/validate_figures.py` | Figure assets, identifiers, captions and alternative text for documented static and computed figure syntax. |
| `python scripts/validate_code_snippets.py` | Visible listing IDs, captions and prose references, Python syntax, and basic fixture provenance. |
| `python scripts/check_manuscript_style.py` | Advisory checks for placeholders, boilerplate, list density and repeated openings. |
| `python scripts/validate_research.py` | Validates source and dataset records, provenance, research depth, curriculum links and the research queue. |
| `python scripts/validate_bibliography.py` | Reconciles verified research metadata with BibTeX and detects duplicate identities. |
| `python scripts/validate_claim_evidence.py` | Checks claim links, source eligibility, locators, scope and independent review records. |
| `python scripts/validate_market_rules.py` | Checks document and rule links, effective intervals, supersession and the dates required for verified status. |
| `python scripts/generate_research_map.py` | Checks generated lesson mappings and coverage against the canonical registries. Pass `--write` to regenerate the two research views. |
| `python scripts/validate_all.py` | Runs curriculum, manuscript, citation, code and research checks. |
| `uv run --locked --all-groups python scripts/validate_lab.py --execute` | Checks laboratory manifests and references, runs registered Python snippets against expected stdout, and executes the companion notebook in a clean kernel. |
| `quarto render --to html` | Validates the main Quarto book and its cross-document rendering. |
| `quarto render editorial/calibration-samples --to html` | Executes the Python cells without a frozen cache and checks the isolated editorial preview. |
| `python scripts/lesson_workflow.py --inspect` | Reports the current candidate, active lesson and pending gates using the canonical ledger. Omit `--inspect` for a failing preflight when a gate is closed. |
| `python scripts/render_lesson_preview.py` | Builds the authorized lesson and approved context in an ignored HTML preview for separate reader inspection. |

## State invariants

- `PROGRESS.yaml` is JSON-compatible YAML 1.2 and parses with the Python standard library.
- Every curriculum section exists implicitly with `default_section_status`; `section_overrides` stores only exceptions.
- Zero in-flight sections is valid only when `active_section` is `null`.
- Exactly one in-flight section requires the same ID in `active_section`.
- Infrastructure phases through Phase 07 require an empty manuscript and `active_section: null`. A pending author approval blocks lesson activation. The candidate version and edition must match the canonical curriculum.
- A section outside the active/approved states may not have a manuscript file.
- `ready_for_approval` and `approved` require different author/reviewer IDs and all approval gates.
- A non-default status requires a matching immutable history event.
- History transitions must follow the charter state machine; approval requires recorded `in_review` and `revising` stages.
- An approval event pins the repository-relative manuscript path and SHA-256 of UTF-8 text with LF line endings. A mismatch requires reopening and reapproval. Pull request validation compares section transition history to the base branch commit. A local validation run can set `BOOK_APPROVAL_BASE` to a full commit ID for the same check. Editors still verify new approvals and reviewer identities.

The curriculum validator checks declared structure and links, including formal concept ownership, sequenced competency paths and evidence-role links. Semantic coverage, undeclared prerequisites, academic correctness and reviewer independence require editorial evaluation. See the [Phase 03 audit](reviews/phase-03/final-curriculum-audit.md).

## Citation rules the script cannot prove

Human audit must still verify that the cited passage supports the exact claim, the version applies to the delivery date, locators are correct, paraphrase is original, authority is appropriate, and contradictory evidence is represented fairly.

## Code rules the script cannot prove

Human quantitative review must still verify units, signs, time zones, publication lags, leakage, data revisions, baselines, stochastic reproducibility, solver status, numerical tolerances, and agreement between displayed results and executed artifacts.

## Continuous integration

`.github/workflows/validate.yml` installs the locked laboratory, runs validators and offline tests, executes companion calibration and renders both HTML projects. PDF remains a release target because it requires an additional toolchain and visual review. Use the supported source forms in [Publication guide](PUBLICATION_GUIDE.md) and see [Computational testing policy](COMPUTATIONAL_TESTING_POLICY.md) for run commands and scope.

