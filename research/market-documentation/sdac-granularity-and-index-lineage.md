# SDAC delivery granularity and index lineage

Research lane: official implementation and historical comparability. Checked on 2026-12-01. Applicable lessons are provisional against curriculum candidate `1.0.0-rc.1`.

| Evidence register | Passage inspected | Appropriate use |
|---|---|---|
| SRC-0103 / DOC-101 / RULE-101 | Joint implementation release, 2025-10-01, p. 1 opening paragraph | Establish trade-day versus first delivery-day implementation for coupled SDAC. |
| SRC-0104 / DOC-102 / RULE-117 | EPEX index specification Release 0001A, §1.1.2 and Germany §2.6.1 | Distinguish the German native quarter-hour result from the derived ID60 series. Check applicability by index release. |
| SRC-0105 / DOC-103 / RULE-102 | BK6-18-059 decision point 2 and Gründe I, pp. 2–3 | Establish the separate historical German-Austrian capacity-model transition described in the decision. |
| SRC-0119 | SMARD announcement of 2025-10-10 | Confirm the provider's announced post-transition DE-LU data availability context. |
| SRC-0114 / DS-101 | SMARD data-use notice, wholesale price rights qualification | Check whether a precise data series may be bundled and whether this changes if the terms change. |

## Research question and evidence

Can a textbook compare German day-ahead prices across historical sample windows without mixing different price-forming products, regions, or observation clocks?

The joint release identifies 2025-09-30 as the trading day of the SDAC switch and 2025-10-01 as the first delivery day. SMARD separately describes the switch from hourly to 15-minute products and reports that a technical issue delayed the initial display of the new prices. Native auction granularity, publication to a vendor, provider display, and actual local receipt therefore belong in different fields. The release alone does not determine the intraday auction or balancing settlement interval.

The July 2026 EPEX specification describes the DE-LU 15-minute market clearing price and a German ID60 field delivered hourly but derived from 15-minute auction outcomes. The resulting hour-labelled index can be useful as an analytical target with an exact definition. A native historical hourly auction is a different price-formation regime. Verify aggregation and revisions in the exact provider documentation rather than inferring them from the field label.

The Bundesnetzagentur 2018 decision concerns an earlier zone and cross-border transfer-capacity change. Its reasoning identifies the planned division of the previously joint DE/LU/AT zone and the associated introduction of congestion management. The decision sets 2018-10-01 for the changed transfer-capacity and margin model. This justifies an independent geography breakpoint in a research data manifest. Confirm that a particular provider actually used the expected bidding-zone code and preserved the original geography.

## Method and proposed reproducible exercise

Use synthetic prices with no redistribution dependency. Construct two historical records with visibly different zone identifiers and three price fields: historical native hourly MCP, post-switch native 15-minute MCP, and a labelled pedagogical hourly aggregate. Attach currency, source label, native resolution, bidding zone, trading date, UTC delivery interval, publication and first receipt. Calculate same-native-period MAE in matching periods. If instruction calls for a comparison at a common resolution, define the aggregation explicitly and report it as a different estimand. Add separate markers for the geography and product breaks.

Use the lesson's controlled leakage comparison for the archived field question. Preserve identical scoring rows, origin schedule, comparator and metric. Only the invalid control admits retrospective provider display values or after-gate data. An improvement under those inputs is a demonstration of invalid availability assumptions in the synthetic exercise, with no empirical performance claim.

## Evidence limits and remaining retrieval

Obtain main and fallback EPEX trading notices, an exact historical dataset field dictionary and licence, publication/first-receipt archives, and the time-zone convention for each venue rule. An original NEMO or TSO trade or settlement export requires its own agreement and provenance. The source documents establish the transition and index meaning at the cited passages. They leave the realized trader information set, execution, and any claimed historical profit open.
