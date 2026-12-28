# A — Electricity market and power trading review

**Reviewer:** `codex/phase-03/market-research` · **Reviewed:** Phase 02 baseline · **Date:** 2026-11-28

**Recommendation:** Revise the dated product fixtures, fundamentals-to-position handoff and commercial ledger before approving the curriculum. The material fits within the present lesson structure.

## Coverage and strengths

P01 develops interval energy, dispatch limits, metering boundaries and congestion ahead of P02 price formation. P02 connects fuel, carbon and residual load to competition and scarcity, and gives capture prices a dedicated place. P03 supplies the institutions, products, coupling, balancing and integrity framework. P08.C03 treats forecasts as inputs to decisions and separates implementable policies from hindsight. P09 reaches positions, hedges, execution frictions, tail risk and attributed P&L. P10.C04.L04 applies those pieces to a richer decision replay. This is a strong throughline.

The existing pathway covers power versus energy in P01.C01.L01–L02, installed rating and actual dispatch in P01.C02.L02–L03, commercial schedules versus flow in P01.C03.L02–L03, EPEX SPOT/EEX/ECC in P03.C01.L03, forwards/futures/PPAs in P03.C01.L04, and congestion mitigation in P01.C03.L04. Auction clearing, intraday auctions, continuous price-time matching and reserve qualification each have a teaching home. Track B shows how dated capacity and actual flow can matter differently to a trader.

## Findings

| ID | Severity | Affected lessons | Evidence from the baseline and recommended change |
|---|---|---|---|
| A-01 | MAJOR | P03.C02.L01, P03.C03.L01, P04.C02.L03, P13.C03.L01 | The clock lesson asks for a historical distinction but leaves the regime unspecified. P03.C03.L01 uses two hourly bids with no era, and the data and capstone lessons refer to a generic granularity break. Put the DE-LU SDAC MTU switch into the fixtures by trade date and delivery date. Compare native historical hourly prices, native post-switch quarter-hour MCPs and a documented derived 60-minute index as three distinct targets. An hour-long order structure may still have venue-specific meaning in a quarter-hour clearing regime. Require the dated product specification to choose the example. |
| A-02 | MAJOR | P04.C01.L02, P06.C03.L02–L03, P03.C04.L01 | A shifted forecast and a removed plant are useful isolated exercises. The curriculum omits a worked trader update joining forecast vintage, revised residual-load scenarios, outages and commercial exposure. Add a shared two-origin example with archived NWP run, valid time and first observed availability, ensemble uncertainty, planned or unplanned outage, fuel/carbon inputs, hydro and cross-border assumptions, and a hold-versus-rebalance decision. Use a hand-worked path and keep weather physics at the level needed to explain demand, wind and PV. |
| A-03 | MAJOR | P09.C03.L03–L04, P10.C04.L04 | The existing toy replay has late and cancelled orders. The strategy application adds partial fills and an imbalance concept, but its source and review routing currently lacks the dated market track. Join one case from fundamental update to order admission, partial fill or rejection, declared nomination assumptions, measured delivery, BRP settlement, signed cashflow attribution and an ex-post risk review. Compare hold, simple prospective and isolated hindsight controls. Route review through market, risk and optimization evidence. |
| A-04 | MINOR | P03.C05.L02–L03, P07.C04.L03 | Capacity and activated energy appear separately, as do reBAP and an earlier estimator. Make the three economic ledgers explicit in one exercise. Name capacity procurement, TSO–BSP activated energy settlement, and TSO–BRP imbalance settlement. Use labelled quantities and units, and show how a dated adjustment prevents double counting. |
| A-05 | MINOR | P02.C01.L01, P12.C01.L04 | Supply, demand and elasticity are taught before the difference between wholesale marginal price and a site’s total bill becomes explicit. Add a wholesale-versus-delivered-cost boundary and link the later site-specific example. Distinguish hedged procurement, contract terms and applicable network charges, levies and taxes from exchange MCPs. |
| A-06 | MINOR | P01.C03.L03, P03.C03.L02–L03, P04.C04.L03 | Flow versus schedules is already introduced. Make the toy comparison use separate physical rating, security-constrained commercial allocation/domain, nominated or scheduled flow, and metered flow columns. Attach units and reference direction. Follow CACM and the applicable capacity-calculation-region specification rather than extrapolating a pedagogical border limit into a current rule. |
| A-07 | MAJOR | P03.C02.L02, P04.C04.L01/L03, P13.C03.L01–L02 | The bidding zone lesson describes DE-LU without an explicit historical break. DE/LU/AT was split effective 2018-10-01. A benchmark series named Germany and dated 2012–2017 predates both the split and the 2025 SDAC granularity break. Keep historical zone and market labels in evidence and scores, and require separate era cutoffs for geographical versus product changes. Treat the benchmark's exact bidding-zone provenance as a field-level check. |

The capstone should attach numeric decisions to the common ledger. A model that wins on MAE can fall behind economically after execution costs or miss hours whose errors carry the largest imbalance or capacity cost. P08.C03.L04 already provides the starting comparison. In its application, the signal, executable decision, filled volume, physical delivery and final economic outcome should remain separately visible.

## Primary-source spot checks

- The joint SDAC implementation announcement records go-live on trading day **2025-09-30** for first delivery day **2025-10-01**. SMARD confirms the change from hourly to quarter-hour products and reports its own publication separately. This supports the historical boundary in A-01. [ENTSO-E SDAC implementation releases](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) · [Bundesnetzagentur SMARD publication note](https://www.smard.de/en/15-minute-wholesale-prices-available-218078)
- EPEX's July 2026 market index description, Release 0001A, §2.6.1, p. 25 lists the German native 15-minute MCP alongside an ID60 index for delivery hours of the 15-minute auction. A derived series requires its own aggregation formula and methodology/version. [EPEX market index description](https://www.epexspot.com/sites/default/files/download_center_files/EPEX%20SPOT%20Indices%202019-05_final.pdf)
- Bundesnetzagentur decision BK6-18-059 annex, printed p. 2, explicitly dates the former DE/LU/AT market-area separation and short-term DE/LU–AT capacity treatment to 2018-10-01. The MNA decision references the implemented split. [BK6-18-059 decision and annex](https://bundesnetzagentur.de/DE/Beschlusskammern/1_GZ/BK6-GZ/2018/BK6-18-059/BK6-18-059_beschluss_vom_13_07_2018.pdf?__blob=publicationFile&v=1) · [BK6-18-098 summary](https://www.bundesnetzagentur.de/DE/Beschlusskammern/1_GZ/BK6-GZ/2018/BK6-18-098/BK6-18-098_beschluss_vom_04_10_2018.html?nn=861698)
- Regulation (EU) 2017/2195 distinguishes balancing energy settlement (Title V, ch. 2), imbalance settlement (ch. 4), and balancing capacity settlement (ch. 5). Article 49 addresses imbalance adjustments. For German cashflow topology or exact signs, obtain the applicability-date national methodology and provider roles. [Electricity Balancing Guideline](https://eur-lex.europa.eu/eli/reg/2017/2195/oj/eng) · [German TSOs reBAP publication](https://www.netztransparenz.de/en/Balancing-Capacity/Imbalance-price/Uniform-imbalance-price-reBAP)
- DWD's ICON database document distinguishes forecast cycles and documents deterministic and ensemble products (§1, ch. 13). Provider documentation enables a synthetic two-origin exercise. Exact public availability in the selected historical sample needs timestamped archives or an explicit synthetic assumption. [DWD ICON database reference manual](https://www.dwd.de/SharedDocs/downloads/DE/modelldokumentationen/nwv/icon_d2/icon_d2_dbbeschr_aktuell.pdf?nn=344870&view=nasPublication)

## Items to record in the versioned market register

| Applicability key | Verification artifact at lesson stage |
|---|---|
| DE-LU and predecessor zone; SDAC daily products | Controlling zone map and effective interval, trade-versus-delivery changeover date, native series identifier, product document revision, and index calculation if applicable |
| Day-ahead and intraday orders and gate times | Venue, local versus cross-zonal cutoff, delivery time, market process, admission and order type, effective dates, source edition, and observed price publication |
| Flow-based coupling and SIDC transmission | Border, period, relevant capacity-calculation region and methodology, domain or NTC field, rights if explicit, and separate scheduled versus observed flow sources |
| Balancing and participation | TSO/control area, BRP/BSP role, product and direction, prequalification, distinct capacity/activation/imbalance pricing and adjustment methodology, publication/finality and effective interval |
| Futures, PPAs, industrial bill, integrity | Contract or exchange specification, clearing and collateral conditions, site tariff applicability, subject and venue eligibility, and binding version or legal interpretation |

The review verified representative sources rather than individual venue rules for every product, border, participant class and date. The approval packet for each lesson needs these precise applicability records.

## Chapter score inputs

These are reviewer estimates for the domain and commercial dimensions on the Phase 02 baseline. They do not substitute for the full rubric.

| Chapters | Domain /15 | Trading relevance /10 | Reason |
|---|---:|---:|---|
| P01.C01–C02 | 14 | 8 | Strong quantitative fundamentals. Actual output, capacity and outage claims need sourced context. |
| P01.C03 | 13 | 8 | Appropriate network scope, with room to sharpen capacities and flow terminology. |
| P01.C04 | 14 | 8 | Relevant asset and process entry points. |
| P02.C01–C02 | 13 | 9 | Strong marginal cost and fuel/carbon sequence. Separate total bills and teaching-market simplifications. |
| P02.C03 | 13 | 9 | Meaningful renewable regimes and economics. Keep Dunkelflaute and capture prices market- and period-specific. |
| P03.C01 | 14 | 9 | Good institutions and contracts. Dated settlement and exact specification details remain. |
| P03.C02–C03 | 11 | 9 | Important market coverage with unpinned market eras in the primary examples. |
| P03.C04–C05 | 13 | 9 | Good role and order mechanics. Make role-specific settlement and timeline explicit. |
| P09.C01–C02 | 14 | 9 | The commercial/risk bridge serves later constraints. |
| P09.C03 | 13 | 8 | Execution and hindsight guardrails present. Add full market-to-cash ledger. |
| P10.C04 | 12 | 8 | Strong application opportunity. Specialist market review and feasible execution are still underspecified. |
| P13.C03 | 12 | 8 | Capstones have distinct tasks. Pin regime and claims to data rights and evidence. |
