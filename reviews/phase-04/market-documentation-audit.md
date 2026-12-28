# Independent market documentation audit

Reviewer `p04_methods` · 2026-12-01 · Provisional curriculum candidate `1.0.0-rc.1`

This audit examines scoped statements in the Phase 04 official-document, market-rule, dataset and claim registers. The reviewer did not discover the official sources or author the claims examined here.

## Direct claim checks

| Claim | Verdict | Independently inspected passage and scope |
|---|---|---|
| `CLM-0001` | **Pass** | Table 4 of the BIPM SI Brochure, ninth edition with the 2026 update, gives watts in J/s in the power row. Interval energy and settlement conventions require their own sources. [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure) |
| `CLM-0003` | **Pass** | Page 1 of the joint implementation release confirms trading on 2025-09-30 for delivery on 2025-10-01. The verified event applies to the coupled day-ahead market time unit. [SDAC implementation release](https://www.epexspot.com/sites/default/files/download_center_files/SDAC%20PR%20-%2015-Minute%20MTU%20in%20SDAC%20-%20implemented.pdf) |
| `CLM-0004` | **Pass with corrected direct source** | Printed p. 29 n. 6 of the joint regulator monitoring report confirms that the former area ceased on 2018-10-01, leaving a Germany–Luxembourg zone and a separate Austrian zone. The direct locator passes with `SRC-0123`. The initial direct link to `SRC-0105` fails this narrower evidence test because the July decision concerns capacity methodology and describes the split prospectively. Retain the decision for `RULE-102` and for context. [2019 monitoring report, version dated 2020-01-13](https://data.bundesnetzagentur.de/Bundesnetzagentur/SharedDocs/Mediathek/Monitoringberichte/monitoringbericht_energie2019.pdf#page=31) · [Decision BK6-18-059](https://bundesnetzagentur.de/DE/Beschlusskammern/1_GZ/BK6-GZ/2018/BK6-18-059/BK6-18-059_beschluss_vom_13_07_2018.pdf?__blob=publicationFile&v=1) |
| `CLM-0005` | **Pass** | The 2025-10-10 SMARD announcement reports an initial platform access problem for the new quarter-hour day-ahead prices. This supports a provider-specific historical observation. Exact first-receipt timestamps and market-wide availability are outside the evidence. [SMARD announcement](https://www.smard.de/en/15-minute-wholesale-prices-available-218078) |

## Rule applicability and data rights

- `RULE-101` and `RULE-117` separate the native 15-minute auction result, the derived ID60 field and the historical native hourly product. The index remains pending while the effective interval and data agreement are unresolved. [EPEX SPOT index specification](https://www.epexspot.com/sites/default/files/download_center_files/EPEX%20SPOT%20Indices%202019-05_final.pdf)
- `RULE-103` is scoped to the original adopted CACM text. Article 47(2) has a noon market-time rule and a historical regional exception. Article 47(3) separately addresses order submission. Venue status, later amendments and exceptional procedure must be checked for a target delivery period. [Original CACM regulation](https://eur-lex.europa.eu/eli/reg/2015/1222/oj/eng)
- `RULE-104` matches ENTSO-E's 2024-06-13 implementation date and standard IDA1/IDA2/IDA3 gates at 15:00 D–1, 22:00 D–1 and 10:00 D. IDA3 addresses the second half of the delivery day. Target-date incident or partial-decoupling notices still matter. [ENTSO-E implementation overview](https://www.entsoe.eu/network_codes/cacm/implementation/ida/)
- `RULE-105` correctly records the 30-minute cross-zonal default beginning 2026-01-01. Include the separate Article 5(3) conditions for Energy Community Contracting Party borders when discussing applicability, as well as approved derogations and Article 5a. `RULE-106` remains pending for the distinct local venue gate. [ACER Decision 11/2025, Annex I](https://eepublicdownloads.entsoe.eu/clean-documents/nc-tasks/ACER-Decision-11-2025-intraday-cross-zonal-gate-times-AnnexI_0.pdf)
- `RULE-111` appropriately leaves the FlexRL effective date blank. The 2026-10-08 announcement supersedes the original planning target for 2026-11-04 delivery and ties launch to stable processing. A later dated production notice and applicable terms are required to claim implementation. `RULE-113` through `RULE-116` also remain appropriately pending for specific activation, prequalification, reBAP or access use. [German TSO FlexRL notice](https://www.regelleistung.net/de-de/Marktinformationen/Laufende-Projekte/FlexRL)
- All five audited dataset entries retain unresolved redistribution status. SMARD’s general downloadable-data CC BY 4.0 language appears alongside a specific wholesale-price licensing review. `DS-101` properly preserves that caveat. Provider publication, historical receipt and permission to redistribute can each differ. [SMARD data use](https://www.smard.de/en/datennutzung)

## Findings and disposition

| Finding | Severity | Required disposition |
|---|---|---|
| `P04-MKT-01` | Major | For `CLM-0004`, make `SRC-0123` and p. 29 n. 6 the direct register evidence. Record the successful independent recheck against that citation. Keep the decision as context or as the direct authority for the separate methodology claim. |
| `P04-MKT-02` | Minor | Make `RULE-105` explicit about Article 5(3) if used beyond the scoped ordinary cross-zonal default. Require a delivery-date and border-specific applicability check before promoting it into a lesson packet. |
| `P04-MKT-03` | Major | Reconcile `supersedes` in the rule register and policy example with `supersedes_rule_id` in the rule template and validator. Current null values prevent a substantive broken link today. Existing automation cannot reliably catch a broken link written under the documented alternate name. See the [infrastructure review](research-infrastructure-review.md). |

The scoped evidence is suitable for provisional intake after the register records the corrected direct citation. The unresolved operative rules and rights remain pending. The formal curriculum and manuscript gates remain with the author.
