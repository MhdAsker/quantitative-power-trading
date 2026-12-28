# Agent E · Battery storage and industrial flexibility review

**Reviewer:** `/root/forecast_assets`, independent of the Phase 02 curriculum author  
**Reviewed edition:** `phase-02-proposal`  
**Scope:** Tracks C and D, including P01 physical foundations, P08 paired uncertainty, P10 optimization, P11–P12 application and P13 capstones.

## Strengths

- P01.C04.L01–L02 establishes power, duration and energy balance before storage economics in P02.C03.L04. P11.C02 and P11.C03 progress from a manual and deterministic schedule to MILP, locked commitments, reserve products and stochastic recourse.
- P11.C03.L02 requires an award, activation, availability and settlement ledger. P11.C04.L03 and P13.C03.L03 distinguish a perfect-information comparator and actual settlement evidence.
- P12.C01 starts with production regimes and a calendar-aware load baseline. P12.C02 progresses from a manual shift through an LP envelope and a shared-machine MILP. P12.C03–C04 add uncertainty, aggregation, counterfactuals, behind-the-meter storage, controls and verification.
- The two tracks can share time semantics, stochastic dispatch mechanics, prices and loss evaluation while preserving the independent constraints of a factory and a grid-connected battery.

## Findings

### E-01 · MAJOR · State and commercial commitments must survive a rolling-horizon boundary

**Lessons:** P11.C01.L02, P11.C02.L02–L04, P11.C04.L03, P13.C03.L03.

The LP/MILP comparison fixes final energy in a single toy horizon. The intraday replay mentions locked trades and state but has no acceptance check relating the next starting state to the realized trajectory. A daily reoptimizer could pass the current single-day examples while creating artificial energy by resetting the battery at midnight.

Bind the initial state to telemetry or a stated estimate and roll forward realized net charge, including loss and activated energy. Carry accepted trades and reservations through reoptimization and freeze elapsed dispatch. Test continuity across two horizons and include a case in which fixed-final-energy, salvage-value or longer-lookahead assumptions affect the decision. Match initial and terminal treatment, feasibility, fees and activation semantics between implementable and perfect-information policies. Label technical potential, simulated net value and verified settlement receipts as distinct results. Replaying historical conditions alone does not establish realized revenue.

### E-02 · MAJOR · Shared inverter headroom alone cannot establish reserve deliverability

**Lessons:** P11.C03.L01–L04, P13.C03.L03. **Prerequisites:** P08.C02.L03–L04, P10.C03.L01–L04, P11.C02.L01–L04.

Reserve headroom, stacked commitments and stochastic dispatch appear in order. The co-optimization fixture does not require separate upward/downward AC-power feasibility and state-of-charge feasibility under activation paths. Testing only a nameplate limit can accept a 1 MW upward reservation against an illustrative half-hour delivery profile even when start energy is 0.25 MWh. In that example, a discharge efficiency of 0.9 requires approximately 0.556 MWh from the cell. These are synthetic teaching inputs.

Run a paired fixture in which power headroom passes but energy delivery fails. Specify sign, metering boundary, award time, activation scenario timing, availability, and separate energy and capacity settlement entries. Use a common commitment across scenarios indistinguishable at the commitment instant, then allow recourse only after relevant information arrives. Check simultaneous obligations, derating, signed activation and the treatment of shortfall. Distinguish allocation, simulated dispatch and observed delivery in the output.

The German TSO index lists a German prequalification document dated 7 October 2026 and a separate English version dated 5 July 2024. The artifact date alone does not establish applicability to a delivery date. Use the signed product rules, limited-energy conditions and effective version in the eventual lesson's verification packet. [German TSO prequalification index](https://www.regelleistung.net/de-de/Anbieter-werden/Pr%C3%A4qualifikationsverfahren) · [German conditions dated 7 October 2026](https://www.regelleistung.net/cdn/files/64507326-b71c-41b0-cdb6-08df1e03d14c/pq-bedingungen-2026_10_07.pdf)

### E-03 · MAJOR · A cheaper load trajectory must preserve the promised production service

**Lessons:** P12.C01.L03, P12.C02.L01–L03, P12.C03.L04, P12.C04.L02–L04, P13.C03.L04.

The current curriculum has minimum runs, shared machines, output targets and operator validation. The worked examples need an explicit comparator linking load shape to equivalent production quantity, quality and deadlines. Energy-neutral shifting and curtailment with a production penalty also need separate feasible sets. A model that shifts a meter draw beyond the deadline or omits rebound may still report a lower interval energy bill.

Keep the 3 MWh by-inspection shift and the four-slot LP. Compare an admissible schedule with a lower-cost but invalid one violating one output or timing constraint. Introduce a service/output check and keep native demand, energy-neutral shift, curtailment and rebound in distinct accounting entries. Carry that check into the shared-machine MILP and joint battery/site problem. Use a baseline chosen from pre-action information, compare like production schedules and work through sensitivity to the rebound horizon. Teach the evidence ladder from illustrative flexibility envelope to simulated operations to process performance validated by metering, production records and a clear measurement design.

The IJmuiden steelmaking study is a useful example of a process-specific assessment whose technical constraints and context limit transfer. It provides neither German tariffs nor realized value for a different plant. [Original steelmaking case study](https://doi.org/10.1007/s12053-018-9623-y)

### E-04 · MAJOR · Procurement and compensation need a site-meter boundary

**Lessons:** P12.C01.L04, P12.C03.L03–L04, P12.C04.L01–L04, P13.C03.L04.

The tariff lesson uses two hypothetical tariffs, the measurement lesson checks counterfactuals and the joint-dispatch lesson balances battery and site meter. A capstone can still confuse wholesale price spread with the marginal cash outlay for site import or double-count avoided charges, export credit and independently contracted flexibility payment.

State the actual settlement meter, aggregation interval, contract scope and billing-window peak definition before applying a price or charge. Keep import cost, export credit, peak charge, verified service payment and lost production cost separately attributable. Illustrate a shift that reduces wholesale-indexed energy cost but increases the billing peak, and show a simulated dispatch with lower nominal price cost but uncertain eligibility for service compensation. Require a no-action comparator and sensitivity to contract and baseline choices. A German empirical implementation needs applicable tariffs and aggregation rules for the exact site and date. The illustrative example can retain hypothetical contract terms.

### E-05 · MINOR · Degradation and availability should change a decision

**Lessons:** P11.C01.L03–L04, P11.C04.L01, P11.C04.L03.

Use a small sensitivity in which a throughput penalty or degraded usable capacity reverses the decision to dispatch. Identify the engineering quantity as an assumption and separate calendar loss, cycling and costs outside the short-horizon model. In the availability forecast, distinguish downtime from unavailable or late telemetry, record censoring and the label-maturity rule, and compare with a persistence or maintenance-calendar baseline. A telemetry anomaly detector does not establish causation or remaining asset life.

### E-06 · SUGGESTION · Name the comparison units for technical, commercial and realized outcomes

**Lessons:** P11.C02.L01, P11.C04.L03, P12.C04.L04, P13.C03.L03–L04.

Provide one small results schedule showing physical feasibility indicators, eligible MW/MWh, simulated net EUR or equivalent-output EUR, and evidence-backed settlement or measured results where available. Keep revenue-at-risk relative to a named revenue benchmark and use a documented signed loss when reporting expected shortfall. This reinforces the connection to P09.C02.L02 without teaching financial risk again.

## Chapter diagnostics

| Chapter | Strongest planned evidence | Main remaining design test |
|---|---|---|
| P11.C01–C02 | Energy balance, losses, exclusive-mode MILP and forecast-driven schedules | Reject a midnight state reset and carry locked obligations. |
| P11.C03–C04 | Distinct reserve records, joint commitments, risk, telemetry and profitability limits | Prove power and sustained energy feasibility on the same activation path. |
| P12.C01–C02 | Operating regimes, industrial tariffs, LP and shared-machine MILP | Reject a cheaper schedule with missed service output or deadlines. |
| P12.C03–C04 | Uncertainty, aggregation, rebound, controls and joint dispatch | Reconcile counterfactual costs and meter boundaries with equivalent production. |
| P13.C03 | Both asset capstones have distinct prerequisite sets | Verify fixtures, notional prices and evidence boundaries before claiming observed commercial outcomes. |

**Review recommendation:** Requires targeted revisions. Both tracks have suitable chapter architecture. The next approval check should require executable rejection tests for infeasible state or production and a declared basis for commercial valuation.
