# Phase 04 citation integrity audit

Reviewer `p04_asset_audit` · 2026-12-02 · Curriculum candidate `1.0.0-rc.1`

Matched all 12 claim records to the signed domain reviews and checked the changes requested by those reviews. I independently reopened the official SDAC and joint regulator documents, the Lago benchmark, the Gneiting and Raftery article, the NeurIPS method and the pinned Seifert study. My earlier asset audit also checks the Hirth definition directly.

| Claim | Recorded reviewer | Source and applicable limit |
| --- | --- | --- |
| `CLM-0001` | `p04_methods` | `SRC-0101`, SI Brochure Table 4. The W = J/s relation supports the unit definition. Settlement and averaging conventions require separate evidence. |
| `CLM-0002` | `p04_asset_audit` | `SRC-0301`, Hirth §3.1 equations (1)–(3). Hourly wind generation weights the value numerator. Positive generation and a nonzero base price limit the ratio. |
| `CLM-0003` | `p04_methods` | `SRC-0103`, release p. 1. The event concerns implementation in SDAC, with separate trading and initial delivery dates. |
| `CLM-0004` | `p04_methods` | `SRC-0123`, printed p. 29 n. 6 gives the implemented boundary and date. Printed p. 226 provides corroboration. `SRC-0105` supports capacity-methodology context. |
| `CLM-0005` | `p04_methods` | `SRC-0119`, announcement body paragraphs 1–2. The report concerns SMARD during the transition. |
| `CLM-0006` | `p04_official` | `SRC-0003`, Tibshirani §2.1 equation (1). The displayed least-squares objective applies the L1 bound to the slopes with standardized predictors. |
| `CLM-0007` | `p04_official` | `SRC-0002`, Koenker and Bassett §3, Definition, printed p. 38. The target quantile determines asymmetric weights. The objective permits multiple minimizers. |
| `CLM-0008` | `p04_official` | `SRC-0203`, Gneiting and Raftery §2.1 equation (1), printed p. 360. The expected reward and strict inequality apply within the stated class. |
| `CLM-0009` | `p04_official` | `SRC-0201`, Lago et al. §§3.6–3.7 and Table 1. The full historical EPEX-DE span and out-of-sample start are supported by separate portions of the article. The historical benchmark predates both market boundary changes. |
| `CLM-0010` | `p04_asset_audit` | `SRC-0303`, Seifert et al. v4 §5.3 Table 3. The two amounts are modeled totals for a sensitivity case. Hold the percentage because the result depends on the denominator. |
| `CLM-0011` | `p04_official` | `SRC-0204`, Nowotarski and Weron §3.3. Point forecasts act as explanatory variables in conditional quantile estimation. Comparative performance needs separate evidence. |
| `CLM-0012` | `p04_official` | `SRC-0004`, Vaswani et al. §3.2.1 equation (1). Softmax supplies the weights. Applying the weights to the values supplies the output. |

The register now uses §3 for regression quantiles and §3.7 and Table 1 for the EPEX-DE test split. The market-geography claim now draws its direct support from the ex-post monitoring report. During the audit, a secondary locator in that report was found one printed page early. Printed p. 225 concerns load management. Printed p. 226 or p. 29 n. 6 supports the dated bidding-zone separation. Keep p. 29 n. 6 as the primary pinpoint. The attention wording now distinguishes weights and output. [Joint regulator report, printed p. 29](https://data.bundesnetzagentur.de/Bundesnetzagentur/SharedDocs/Mediathek/Monitoringberichte/monitoringbericht_energie2019.pdf#page=31) · [Printed p. 226](https://data.bundesnetzagentur.de/Bundesnetzagentur/SharedDocs/Mediathek/Monitoringberichte/monitoringbericht_energie2019.pdf#page=228) · [Lago et al., §3.6, §3.7 and Table 1](https://repository.tudelft.nl/file/File_c22296e2-2016-441e-b28c-66ff6afba4de#page=7)

`python scripts/validate_claim_evidence.py` passes. It verifies source links, dates, status and recorded reviewer independence. `python scripts/validate_citations.py` also passes. Its warning counts the 68 bibliography entries uncited by the current manuscript. The manual review establishes that the cited passages support the scoped statements. All 12 entries are marked `verified` with `confirmed` independent review. Lesson-level evidence approval remains at the editor's gate. Recheck evidence against each lesson's approved plan, period, manifestation and intended rights before use. [Official-document audit](market-documentation-audit.md) · [Forecasting audit](forecasting-research-audit.md) · [Battery audit](bess-research-audit.md) · [Evidence policy](../../EVIDENCE_POLICY.md)
