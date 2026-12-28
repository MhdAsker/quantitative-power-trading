# Market rules register

**Snapshot version:** `2026-12-02-phase04-provisional`  
**Primary scope:** Germany (DE-LU) and interconnected European wholesale electricity markets  
**Register status:** Phase 03 baseline and provisional Phase 04 verification records.

The [structured market document register](research/market-document-register.yaml) and [versioned rule register](research/market-rule-register.yaml) hold Phase 04 verification records. The baseline below preserves editorial context. Use the records' exact scope, effective interval and controlling locator when evaluating a delivery date. A pending rule is a retrieval task.

This file is a change-controlled index, not a substitute for the governing documents. A rule may be locally accurate yet inapplicable because of product, venue, border, participant role, or delivery date. `verified_on` records inspection, not legal advice.

## Freshness policy

- Critical operational items (product granularity, gate times, order types, price caps, balancing calculation): review every 90 days and immediately after an announced change.
- Structural legal items: review every 180 days and after ACER, EU, or Bundesnetzagentur decisions.
- Never copy a rule into approved prose without checking its effective version and `next_review` date.
- Superseded entries remain in the change log; do not overwrite historical rules needed for backtests.

## Baseline entries

| Rule ID | Dated statement | Authority and controlling source | effective_on | verified_on | next_review | Status |
|---|---|---|---|---|---|---|
| MR-EU-COUPLING-001 | Cross-zonal capacity in EU day-ahead and intraday timeframes is allocated implicitly through single market coupling under the CACM framework. | ACER, [Market rules for different electricity market timeframes](https://www.acer.europa.eu/electricity/market-rules/market-rules-different-electricity-market-timeframes) and [CACM overview](https://www.acer.europa.eu/electricity/market-rules/capacity-allocation-and-congestion-management) | current framework; consult cited legal text for historical use | 2026-11-28 | 2027-05-28 | verified overview |
| MR-EU-SDAC-001 | SDAC implemented the 15-minute MTU on trading day 2025-09-30 for first delivery on 2025-10-01. | [Joint SDAC implementation release, 2025-10-01](https://www.epexspot.com/sites/default/files/download_center_files/SDAC%20PR%20-%2015-Minute%20MTU%20in%20SDAC%20-%20implemented.pdf), p. 1 and [SMARD implementation note](https://www.smard.de/en/15-minute-wholesale-prices-available-218078) | 2025-10-01 delivery | 2026-11-28 | 2027-02-26 | verified for SDAC. Obtain separate terms for order duration, intraday and balancing. |
| MR-DE-ZONE-001 | The split of DE/LU/AT is a separate geography break from the SDAC product change. | Bundesnetzagentur [BK6-18-059, 2018-07-13](https://bundesnetzagentur.de/DE/Beschlusskammern/1_GZ/BK6-GZ/2018/BK6-18-059/BK6-18-059_beschluss_vom_13_07_2018.pdf?__blob=publicationFile&v=1), decision point 2 and application annex | 2018-10-01 | 2026-11-28 | when used with a dataset | verified historical boundary. Check exact benchmark provenance and coding. |
| MR-DE-DA-001 | Current German EPEX SPOT day-ahead indices are based on the DE-LU day-ahead 15-minute auction market; the index document specifies 15-minute instruments and derived base/peak/off-peak measures. | EPEX SPOT, *Description of EPEX SPOT Market Indices*, release 0001A, July 2026, Germany section | document release 2026-07; product applicability must be checked for delivery date | 2026-11-28 | 2027-02-26 | verified specification |
| MR-DE-IMB-001 | German commercial producers and consumers operate with quarter-hourly schedules/forecasts, and the uniform cross-control-area imbalance price (reBAP/IP) settles balance-group imbalance; detailed calculation is governed by the current model description. | German TSOs via Netztransparenz, [Imbalance price](https://www.netztransparenz.de/en/Balancing-Capacity/Imbalance-price) and linked model description | current page; calculation version must be selected by settlement date | 2026-11-28 | 2027-02-26 | verified overview |
| MR-DE-IMB-002 | The German TSO imbalance-price estimator is an operational estimate published no later than 30 minutes after the respective quarter hour and may differ from quality-assured settlement data. | German TSOs via Netztransparenz, [IP estimator](https://www.netztransparenz.de/en/Balancing-Capacity/Imbalance-price/IP-estimator) | current operational service | 2026-11-28 | 2027-02-26 | verified; do not treat as final settlement |

## Phase 03 verification queue

| Lessons | Before using external evidence, confirm | Scope reference |
|---|---|---|
| P03.C02.L01–L02, P03.C03.L01, P04.C02.L03, P04.C04.L01, P13.C03.L01–L02 | Original bidding zone, trading date, delivery date, native product and separately derived hourly index. Verify dataset rights and archived availability separately. | MR-DE-ZONE-001, MR-EU-SDAC-001, [SMARD data-use notice](https://www.smard.de/en/datennutzung), venue index and order specifications valid at delivery. |
| P01.C03.L03, P03.C03.L02–L03, P03.C04.L04, P13.C03.L02 | Border, direction, capacity-calculation region, allocation method and effective version. Identify physical rating, modeled domain, allocated capacity, scheduled exchange and meter measurements separately. | MR-EU-COUPLING-001, applicable approved capacity methodology and publication series. |
| P03.C04.L01–L04, P09.C03.L03–L04, P10.C04.L04, P13.C02.L02 | Venue entitlement, product and auction or book gate, nomination, price impact, fees, delivery and settlement roles along the replay. | Relevant historical and contemporary NEMO, clearing and TSO specifications. |
| P03.C05.L01–L04, P11.C03.L01–L04, P12.C03.L03, P13.C03.L03–L04 | German prequalification and amendments in force, reserve direction, duration and deliverability, BSP capacity and activation payments, and separate BRP reBAP terms. | [German TSO prequalification document index](https://www.regelleistung.net/de-de/Anbieter-werden/Pr%C3%A4qualifikationsverfahren) lists a 2026-10-07 German version and older 2024-07-05 English file. Verify the effective date and transitional provisions in the governing German document before use. |
| P02.C01.L01, P12.C01.L04, P12.C03.L04, P12.C04.L01–L04 | Applicable site contract, tariff, meter boundary and compensation. Distinguish wholesale price from net delivered cost. | Site agreement and date-specific regulator or network operator documentation. |

## New entries

Use the [market-rule template](templates/market-rule.yaml) and [market-document template](templates/market-document.yaml). Add one scoped statement per rule and link the controlling document and locator. Retain the former rule's exclusive end date and point to it via `supersedes_rule_id` when adding its replacement. Leave the start and review dates unknown for pending entries if the source cannot establish them.

## Change log

| Snapshot | Change |
|---|---|
| 2026-11-28 | Phase 0 register created; five official-source baseline entries recorded. |
| 2026-11-28-phase03 | Verified SDAC chronology and the historical zone break. Added lesson-specific verification queue. |
| 2026-12-02-phase04-provisional | Added structured document and rule records with a consistent supersession field and linked source versions. The claim register records direct retrospective evidence for the historical zone break. |

