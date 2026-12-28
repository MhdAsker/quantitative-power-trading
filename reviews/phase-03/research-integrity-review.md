# G — Research integrity review

**Reviewer:** `codex/phase-03/market-research` · **Reviewed:** Phase 02 baseline · **Date:** 2026-11-28

**Recommendation:** Attach distinct evidence roles and claim acceptance criteria to the existing research map. Preserve the boundary between discovery records and claim-approved evidence. The research-library phase should fill passage and permission gaps.

## Strengths

`RESEARCH_POLICY.md` requires exact, inspectable locators, versions, access status, markets and periods before making a claim. It distinguishes operating authorities from original scholarship and reviews. The existing source catalog identifies inspection depth by record and lists searches for missing evidence. The evidence packet supports claim-specific verification and contradictory sources. `validate_citations.py` passed structurally and reported eight uncited bibliography records. That result gives no evidence about the substance of future manuscript claims.

The planned evaluation sequence contains several strong integrity controls. P04.C02.L04 introduces vintages and as-of joins, P06.C04 covers out-of-time comparisons, P08.C03.L02 separates prospective policies and hindsight, P09.C03 acknowledges simulated profits, and P11.C03 separates reserve awards and activation. P12.C03 addresses counterfactuals. Preserve these distinctions in the case acceptance criteria.

## Findings

| ID | Severity | Affected chapters or lessons | Evidence from the baseline and recommended change |
|---|---|---|---|
| G-01 | MAJOR | P02.C02–C03, P03.C03, P06.C03–C04, P09.C03, P10.C03, P13.C03; all other chapters in the map | `research_families` links to broad groups such as ECON, MARKET and TS. The generated map lists plausible questions, but a group blends foundational theory, seminal methods, original empirical work, contemporary research and official documents. Map the six requested evidence roles per chapter to exact candidate IDs, search gaps or reasoned inapplicability. A record can support more than one role only with the corresponding question or passage stated. |
| G-02 | MAJOR | P04.C01.L04, P09.C03.L03, P13.C03.L01–L05 | Synthetic status and dataset manifests are planned. The case acceptance criteria omit a uniform evidentiary ceiling for replayed, calibrated and realized outcomes. Add a capstone research contract pinning source, revision, zone/product/market era, native resolution, forecast origin, received-as-of evidence, exact use and redistribution rights, benchmark, split and test, and evidence class. Keep hindsight data separately flagged. An incomplete archive allows a declared synthetic or retrospective case. Its conclusions must reflect that limitation. |
| G-03 | MINOR | P13.C03.L01–L04 | Chapter-level union routes flow into every lesson. Capstone A requests BESS degradation and industrial metrology while lacking dedicated MARKET and DATA evidence categories. Route A/B to native price and dated cross-zonal methodology, C to awards/telemetry/settlement, and D to process validation and contract/tariff/measurement evidence. Shared ML or platform requirements can remain inherited. |
| G-04 | MINOR | P02.C01, P05.C03, P08.C02, P09.C01–C03, P10.C03 | The catalog provides a credible start and explicitly identifies gaps. Scarcity and market power, dependence-aware statistical inference, joint scenario evaluation, financial settlement and execution measurement, and stochastic formulation verification still need claim-specific foundational and empirical searches. Prioritize these gaps during the research-library phase, including result classification, adequate market comparison samples and evidence against transfer. |

## Representative evidence checks

| Chapter use | Source inspected | What the source can support in the curriculum |
|---|---|---|
| P02.C03 capture price and cannibalization | Hirth, *The market value of variable renewables*, published paper, abstract and §1. [Author-hosted published PDF](https://neon.energy/Hirth-2013-Market-Value-Renewables-Solar-Wind-Power-Variability-Price.pdf) | The paper combines a literature synthesis, regression and calibrated market modelling. Classify the passage and estimand before citing it. Its sample and model do not supply current German quarter-hour estimates. |
| P03.C03–C05 market operation | SDAC implementation record, SMARD publication note and Electricity Balancing Guideline, Title V. [ENTSO-E implementation record](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) · [SMARD publication note](https://www.smard.de/en/15-minute-wholesale-prices-available-218078) · [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2017/2195/oj/eng) | Implementation event, independent dataset publication context and controlling legal framework play different evidence roles. Read the version effective for the specific venue, bidder and delivery interval. |
| P04.C01 and P13.C03 dataset redistribution | SMARD data-use page, general licence text and separate wholesale price notice. [SMARD terms](https://www.smard.de/en/datennutzung) | The provider states its general CC BY 4.0 position and separately identifies an ongoing licensing examination for wholesale prices. Record the exact series, allowed use and edition before distributing course fixtures. |
| P06.C04 and P13.C03 forecasting comparison | Lago et al., publication metadata and abstract, plus epftoolbox provider documentation. [TU Delft publication record](https://research.tudelft.nl/en/publications/forecasting-day-ahead-electricity-prices-a-review-of-state-of-the/) · [epftoolbox data extraction](https://epftoolbox.readthedocs.io/en/latest/modules/data_extract.html) · [epftoolbox DM interface](https://epftoolbox.readthedocs.io/en/latest/modules/statest/dm.html) | The named DE dataset covers 2012–2017, and the published testing interface describes a typically 24-price daily curve. That is a historical reproduction anchor. Confirm geographic provenance, native resolution, revisions and precise reuse rights. Do not treat the published paper’s licence as the data licence. |
| P09.C02 and P10.C03 tails and stochastic objectives | Rockafellar and Uryasev, *Conditional Value-at-Risk for General Loss Distributions*, author text. [University of Washington copy](https://sites.math.washington.edu/~rtr/papers/rtr187-CVaR2.pdf) | The source expressly addresses discrete scenario distributions. A definition check belongs in the tail-loss lesson and a linked formulation check belongs in stochastic optimization. |
| P09.C03 and P10.C04 execution and trading | Narajewski and Ziel, arXiv v3 abstract and journal metadata. [Author preprint record](https://arxiv.org/abs/2104.14204v3) | An original study of an hourly day-ahead auction and quarter-hour intraday auction with estimated impact and costs. The abstract supports discovery and market-era scope. Detailed replication claims need the full methods, date range and result locators. |
| P11.C03 battery co-optimization | Seifert et al., arXiv v4 abstract and version. [Author preprint record](https://arxiv.org/abs/2406.08390v4) | A German case models FCR, day-ahead and intraday choices in one stochastic program. Results are conditional on the input price resolution and scenario construction. The abstract does not establish actual awards, delivery or settlement. |
| P12.C02–C03 industrial scheduling | Summerbell et al., published full text, abstract and case setup. [Cambridge repository copy](https://api.repository.cam.ac.uk/server/api/core/bitstreams/0ca8a8dd-ec64-4899-8c31-0817d722b4f4/content) | The paper estimates potential savings at one UK cement plant using alternative schedules and inventory constraints. It is an example of plant-specific simulation design. Delivered savings and Germany-specific tariff treatment need separate evidence. |

No empirical effect estimate or authoritative passage about live rules is promoted to manuscript evidence by this review. The chapter research routes should use this distinction to keep several claim types apart.

1. **Theory or method.** Require the original definition, proof or formulation and a scoped teaching derivation.
2. **Historical market description.** Require the effective controlling text and implementation source paired with the data target and observed sample period.
3. **Illustrative output.** Keep assumptions and deterministic fixture visible. The result teaches mechanism.
4. **Retrospective estimate.** Name the data vintage and limitations. Incomplete publication history can support descriptive work when clearly labelled.
5. **Prospective backtest.** Require a reproducible information set, admissible action space and holdout, and document the execution and fee assumptions.
6. **Demonstrated realized outcome.** Require direct field or commercial evidence of what was actually executed, physically delivered, verified and settled. Mark unresolved proprietary evidence as a limitation rather than substituting publicly visible prices.

## Research-grounding score inputs

These are baseline ratings for the research-grounding dimension. They reflect curriculum plans and source routes. Chapter-specific proof of factual accuracy remains an evidence-review task.

| Chapters | /10 | Evidence for rating |
|---|---:|---|
| P01.C01–C04 | 8 | SI and system-operation discovery. Site and asset-specific limits remain. |
| P02.C01–C03 | 7 | Foundational economics and capture-value anchors. Scarcity and carbon/input applicability need more precise routes. |
| P03.C01–C05 | 8 | Official market, coupling, products, balancing and integrity sources. Match exact version to each teaching case. |
| P04.C01–C04 | 7 | Data providers and permissions foregrounded. Field-level received-time and distribution rights remain. |
| P05.C01–C04 | 7 | General quantitative discovery. Exact method references and applications are sparse. |
| P06.C01–C04 | 8 | OTexts, method sources and published electricity benchmark. Price regime and benchmark leakage require care. |
| P07.C01–C05 | 7 | Good method discovery, uneven exact access and power-specific comparisons. |
| P08.C01–C03 | 8 | Scoring, calibration and scenario literature identified. Trace hypotheses across contracts and dependence. |
| P09.C01–C03 | 7 | Tail methods and historical bidding research. Commercial execution and synthetic claim ceilings need explicit evidence routing. |
| P10.C01–C04 | 8 | Solid optimization routes. Stochastic and risk methods need operational evidence for claims about delivery or performance. |
| P11.C01–C04 | 7 | Device economics and reserve research identified. Product permissions and realized settlement records are unresolved. |
| P12.C01–C04 | 7 | Site case, institutional and technical literature. Germany-specific operational and metrology evidence remains. |
| P13.C01–C03 | 7 | Documentation and replay discipline. Improve per-capstone proof standards and identify the actual legally usable data. |
