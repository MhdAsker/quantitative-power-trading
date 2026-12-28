# Phase 04 research readiness report

Prepared for author review on 2026-12-02. The collection maps to curriculum candidate `1.0.0-rc.1`. Formal project state remains Phase 03 awaiting curriculum approval. The Phase 04 library has a separate provisional status in `PROGRESS.yaml`. The curriculum inventory is unchanged, and the manuscript directory contains no lessons. See the [progress register](../../PROGRESS.yaml) and [continuity decision CON-010](../../CONTINUITY.md).

## Infrastructure and inventory

The research workflow records discovery, source identity, inspection depth, claim support, market applicability, experimental provenance and rights. A central source catalog links four intake files. Separate registers hold claims, market documents and rules, dataset rights and open retrieval tasks. Each lesson has a generated research entry with evidence requirements and candidate sources. Twelve research skills cover discovery, domain review, citation and evidence checks, synthesis, and refresh. Existing section research and citation skills point to these checks. [Research library](../../research/README.md)

| Measure | Count |
|---|---:|
| Registered sources with verified bibliographic identity | 63 of 63 |
| Central BibTeX entries, including earlier entries outside this intake | 68 |
| Sources with scoped passages inspected in full text | 54 |
| Abstract-only sources | 4 |
| Metadata-only sources | 5 |
| Inaccessible sources as recorded | 0 |
| Restricted-access sources within the counts above | 1 |
| Peer-reviewed sources | 32 |
| Preprints | 1 |
| Foundational academic references by source type | 6 |
| Official market sources by source type | 14 |
| Official data sources by source type | 6 |
| Industry reports and software documentation by source type | 3 and 1 |
| Detailed notes | 7 literature and 2 market |
| Verified claims with independent confirmation at their recorded scope | 12 |
| Registered datasets | 5 |
| Open retrieval tasks | 18 |

The bibliography audit independently sampled four publication identities and checked the full catalog for metadata consistency. Full-text inspection records the passages examined. The collection has no approved lesson research packet. [Source catalog](../../research/source-register.yaml) · [Bibliography audit](bibliography-audit.md) · [Citation integrity audit](citation-integrity-audit.md)

## Curriculum coverage

The research map spans all 18 research domains and all 201 lessons across 13 parts. Direct sources cover 115 lessons in 44 chapters. The other 86 lessons have domain discovery leads. Twelve lessons have a verified claim, 94 others have an inspected direct source, and nine have direct sources recorded at metadata or abstract depth only. Zero lessons are ready for writing. The generated view gives the exact readiness, source IDs and claim IDs by chapter and lesson. [Coverage by domain, part, chapter and lesson](../../research/COVERAGE.md) · [Machine-readable map](../../research/lesson-research-map.yaml)

| Part | Lessons | Direct sources | Verified claim mapped |
|---|---:|---:|---:|
| P01 · Electricity system fundamentals | 16 | 5 | 1 |
| P02 · Electricity economics and price formation | 12 | 5 | 1 |
| P03 · European and German electricity markets | 20 | 14 | 2 |
| P04 · Energy data engineering and exploratory analysis | 16 | 8 | 1 |
| P05 · Mathematical and statistical foundations | 16 | 3 | 1 |
| P06 · Statistical time series forecasting | 16 | 11 | 0 |
| P07 · Machine learning for energy forecasting | 20 | 13 | 1 |
| P08 · Probabilistic forecasting and decision theory | 12 | 8 | 3 |
| P09 · Trading foundations and financial risk | 12 | 8 | 0 |
| P10 · Mathematical optimization | 16 | 8 | 0 |
| P11 · Battery energy storage and trading | 16 | 13 | 1 |
| P12 · Industrial electricity flexibility | 16 | 12 | 0 |
| P13 · Production systems and integrated research | 13 | 7 | 1 |

## Priority empirical evidence

| Area | Inspected coverage and next evidence requirement |
|---|---|
| Electricity price forecasting | Eight domain sources, seven with inspected full-text passages. The three-study matrix compares historical regularized, neural and exogenous-input benchmarks by market and evaluation design. A longer modern DE-LU sample with native quarter-hour targets, eligible feature vintages and lawful reuse is needed before testing transfer. [Price comparison](../../research/comparison-matrices/price-forecasting.md) |
| Probabilistic forecasting | Six domain sources with inspected passages. The matrix separates marginal calibration and scoring from within-contract trajectory skill. Cross-product scenario dependence and decision value require their own evaluation. [Probabilistic comparison](../../research/comparison-matrices/probabilistic-forecasting.md) |
| Battery trading | Nine domain sources with inspected passages. Three studies compare modeled historical arbitrage, cycling cost, and FCR plus day-ahead coordination. Commercial conclusions require matched availability, awards, activation, feasible delivery, meter and settlement evidence. [Battery comparison](../../research/comparison-matrices/battery-trading.md) |
| Industrial flexibility | Eight domain sources with inspected passages. Three studies cover cement milling, steel scheduling and aggregator roles. Measured savings require an equivalent production counterfactual, applicable tariffs and contracts, and timed meter and rebound evidence. [Industrial comparison](../../research/comparison-matrices/industrial-flexibility.md) |

## Market rules and rights

The market-document register contains 15 records, of which five have verified applicability at the recorded scope and ten remain pending. Five of 17 rule records are verified and 12 remain pending. Scope is tied to venue, geography, product, source version, effective period, and retrieval or verification date. Pending entries include local trading gates, exact index applicability, reserve implementation and settlement details. [Document register](../../research/market-document-register.yaml) · [Rule register](../../research/market-rule-register.yaml) · [Market audit](market-documentation-audit.md)

All five dataset records have unresolved redistribution status. General provider terms, a public article licence, access credentials and a specific series agreement are distinct rights questions. Keep original third-party documents and data outside the repository unless permission has been documented for the intended use. The initial collection contains original notes, bibliographic metadata and links. [Dataset register](../../research/dataset-register.yaml) · [Data licensing policy](../../DATA_LICENSING_POLICY.md)

## Independent audit and validation

Eight independent reports cover infrastructure, bibliography, market documentation, forecasting, optimization, batteries, industrial flexibility, and citation integrity. They checked every registered claim at its recorded scope and sampled the wider library. Corrected findings include source-version trails, an inconsistent supersession field, direct support for the historical market boundary, exact methodological locators, and an unsupported attribution of a trading simulation. Modeled battery and industrial monetary discrepancies are held from use. No unresolved blocker affects provisional library intake. [Consolidated findings](consolidated-findings.md)

| Check | Result |
|---|---|
| `python scripts/validate_all.py` | Pass. Two warnings record 68 entries uncited by the empty manuscript and nine living pages with retrieval dates but no publication year. |
| `python -m unittest discover -s tests -v` | All 17 tests passed, including seven research regression tests. |
| Quarto HTML render | Pass. Rendered the front matter and references page. |
| Pandoc BibLaTeX to CSL JSON conversion | Pass. Parsed 68 bibliography entries. |
| Codex skill manifest validation | Pass for all 20 repository skills, including the 12 research skills added here. |

## Repository changes

| Location | Changes |
|---|---|
| Root policies and state | Added `CITATION_POLICY.md`, `EVIDENCE_POLICY.md`, `DATA_LICENSING_POLICY.md`. Updated `AGENTS.md`, `RESEARCH_POLICY.md`, `RESEARCH_MAP.md`, `MARKET_RULES.md`, `CONTINUITY.md`, `PROGRESS.yaml` and `VALIDATION.md`. |
| `research/` | Added source catalog, four source files, source and claim schemas, claim and market registers, dataset register, research queue, two generated views, nine notes, four exploratory search logs, and four matrices. |
| `references/references.bib` | Synchronized verified source identities to the existing centralized bibliography. |
| `templates/` | Added the source, claim, document and rule templates and a literature review template. Revised `research-note.md`. |
| `.agents/skills/` | Added twelve Phase 04 research skills. Revised the section source-research and citation-audit skills. |
| `scripts/` and `tests/` | Added research, bibliography, evidence and market-rule validators, shared research helpers and the map generator. Integrated the checks and the curriculum view link. Added targeted regression tests. |
| `reviews/phase-04/` | Added eight independent audits, the consolidated findings, and this readiness report. |

## Exact continuation and author decisions

The queue records all 18 open retrieval tasks and the five in priority order. Start with `RQ-003` for current venue-specific gates and product terms. Continue with `RQ-005` for eligible data vintages and rights, `RQ-008` for post-transition benchmark evidence, `RQ-015` for matched battery operations and settlement, and `RQ-016` for industrial service equivalence and cash reconciliation. [Research queue](../../research/research-queue.yaml)

Author review is needed for the Phase 03 curriculum candidate and its freeze, followed by formal acceptance of the provisional Phase 04 library and its initial evidence depth. Decisions about which commercial or site data can be obtained or released remain open. The author can choose how much of that evidence to pursue before separately authorizing a first lesson. The exact lesson plan governs evidence admission when a lesson begins.

**Recommendation 2. Research infrastructure ready, but targeted evidence gaps remain.** The library covers all research domains, records independent checks for every registered claim, and passes repository validation. Market-rule applicability, data permissions and evidence for present-day asset or trading results still require targeted work. The project is paused for author review.
