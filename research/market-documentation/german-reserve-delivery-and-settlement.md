# German reserve delivery and settlement evidence boundaries

Research lane: qualification, activation, BESS deliverability, and balance-group settlement. Checked on 2026-12-01. Applicable lessons are provisional against curriculum candidate `1.0.0-rc.1`.

| Evidence register | Passage inspected | Appropriate use |
|---|---|---|
| SRC-0110 / DOC-108 | German PQ conditions v1.06, cover and version history, Chapter 3 outline and glossary | Identify the technical qualification document, its version, product families, and technical distinctions. Confirm the effective and transitional scope before applying to a delivery period. |
| SRC-0111 / DOC-109 / RULE-111 | TSO FlexRL project timeline and 08.10.2026 update | Document the distinction between an initially scheduled market date and an actual go-live. |
| SRC-0121 / DOC-113 / RULE-110 | German TSO tendering and bidding overview, product length table | Distinguish the capacity and energy products displayed when checked. Obtain operative dated terms before using durations or cutoffs as a rule. |
| SRC-0112 / DOC-110 | reBAP overview, history and quality-assurance note | Identify the correct dated calculation-model branch and separate finality/revision from operational estimates. |
| SRC-0113 / DOC-111 / DS-105 | IP estimator introductory paragraphs | Identify the estimate, service's stated publication timing, and the difference from settlement. |

## Research question and interpretation

What evidence covers technical reservation and activation, and what remains necessary to support a battery reserve revenue claim?

The German qualification PDF defines categories and points to reserve-specific requirements. Its issue date is verified. That date alone does not establish an individual asset's qualification, contractual delivery, product activation or rule-transition treatment. A battery case must separately verify its applicable rule version, asset configuration, product and direction, power headroom, usable energy, obligations, measured activation and the settlement ledger.

Regelleistung.net distinguishes four-hour capacity products and quarter-hour aFRR/mFRR energy products in its published schedule overview. A distinct planned change concerns additional shorter **capacity** products. The FlexRL page identifies BK6-25-212 and the originally envisaged 2026-11-04 delivery date, followed by a newer notice deferring launch until the allocation process is stable at anticipated bid volume. Use an actual implementation notice and dated award data to establish availability. Retaining both timeline entries prevents look-ahead through either regulatory approval or a superseded plan.

Netztransparenz reports a historical reBAP model revision and notes that quality-assured values may be updated. Its IP estimator is a separate publication based on operational data and may deviate from eventual imbalance settlement. The estimator page states a release no later than 30 minutes after the quarter hour in its live service description. That is a nominal publication bound, not a row-level record of when a historical trader obtained each estimate. reBAP concerns BRP imbalance settlement while a BSP's capacity awards and activated energy are governed by separate terms. The two cash-flow accounts need separate quantities, rates, timestamps, rights and audited linkage.

## Proposed calculation and reproducibility scope

Use a fully synthetic fixture with one 1 MW upward reserve obligation for 0.5 h, 0.9 grid-to-cell discharge convention stated as delivered AC MWh divided by cell MWh, and only 0.25 MWh usable starting energy above the floor. A basic inverter headroom test can pass while the energy-duration test fails because 0.5 MWh of AC delivery requires approximately 0.556 MWh at the cell under that convention. Store award, availability, measured activation, and BRP deviation as independent fields. Separate AC and cell meter signs and compare feasible versus energy-short decisions without claiming a particular actual award.

Illustration needs only disclosed assumptions. A prospective replay additionally needs decision-time data receipt and the version applicable to each award. Demonstrated realized revenue requires authorized transaction, activation, delivery, and settlement data with fees, energy losses, outages, qualifications and other committed uses accounted for. Public price and product data are insufficient by themselves.

## Remaining retrieval

Retrieve dated product terms and implementation evidence following the FlexRL deferral, dated prequalification transition and derogation information where applicable, the contemporaneous reBAP model, reserve activation obligations, and any asset-specific documentary rights. Do not assign pending facts a substitute effective date.
