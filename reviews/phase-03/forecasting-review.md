# Agent C · Forecasting, machine learning and validity review

**Reviewer:** `/root/forecast_assets`, independent of the Phase 02 curriculum author  
**Reviewed edition:** `phase-02-proposal`  
**Scope:** P04 data and timing, P06 statistical forecasting, P07 machine learning, P08 probabilistic forecasting and the forecasting handoffs into P11–P13. Assessments apply to planned lessons and fixtures.

## Strengths

- P06.C01 introduces origin, horizon and basic benchmarks before stochastic time-series models. P06.C02 then teaches classical dynamics, exogenous models and recursive/direct forecasting. P06.C04 pairs point metrics with dependence-aware comparison.
- P07.C01 puts temporal evaluation before new models. P07.C02.L03 starts boosting with a residual stump, and P07.C03.L04 already raises pretraining contamination. P07.C04 puts intraday and imbalance labels on distinct clocks.
- P08 distinguishes proper scores and marginal calibration from joint trajectories. P08.C03.L04 explicitly plans a case in which MAE and commercial value rank forecasts differently.
- P13.C03.L01 recognizes the delivery-granularity break. ENTSO-E records the SDAC transition to quarter-hour MTUs from the trading day of 30 September 2025 for delivery on 1 October 2025. The product, zone and target definition must accompany that date. [ENTSO-E implementation history](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/)

## Findings

### C-01 · BLOCKER · Operational validity needs a visible falsification test

**Lessons:** P04.C02.L02, P04.C02.L04, P04.C03.L04, P06.C04.L01, P07.C01.L02–L03, P13.C03.L01–L04.

The timing lesson already distinguishes delivery, publication, ingestion, issuance and decision. Its planned schema lacks a separate observation timestamp and eligibility of a training label at the historical fitting instant. The feature lesson checks a shifted rolling statistic and the validation lesson checks frozen split indices. Both can pass if a selected weather revision, full-sample scaler, late training label or next-auction target entered the design earlier. The proposed examples do not specify a paired score demonstrating the effect of that mistake.

Teach observation, valid/delivery interval, forecast issue, revision/source publication, actual or explicitly assumed receipt, feature eligibility, decision and product gate. Record the chosen label version plus publication or maturity at each fit origin. A timestamped fixture should compare an intentionally contaminated run to a valid run on the same synthetic target rows, train/test partitions, estimator and scoring rule. Inject an exact post-auction target proxy, a final revised value and realized weather in separate checks. Only the contaminated demonstration may see them. Test that the operational feature selector and fit-time label selector reject those inputs, and that the matched comparison exposes artificial skill from the exact proxy. Require preprocessing, feature selection, calibration and tuning to fit inside the appropriate history or inner fold. Purge overlapping outcome exposures or immature labels by the actual target interval and timing policy. Carry the same fields into each capstone manifest. [Lago et al. benchmark, section 5.10](https://jesuslago.com/wp-content/uploads/1-s2.0-S0306261921004529-main-1.pdf)

### C-02 · MAJOR · Weather updates need to change a trader's outlook

**Lessons:** P04.C01.L02, P06.C03.L01–L03, P07.C01.L02, P13.C03.L01.

The curriculum asks readers to choose an available weather run, use operating tags and shift a wind forecast by an issue cycle. The three worked examples lack a continuous chain from a revised weather input to a changed market outlook. Temperature response is generic, and ensembles, cooling demand, hydro availability and capacity-constrained imports have no explicit treatment within the chain.

Use one synthetic two-origin outlook. At the first origin, select available run/member/lead data and assemble a load baseline with piecewise heating and cooling response. Convert wind speed and irradiance with bounded illustrative mappings. At the update, distinguish run revision from member spread and observed weather, then revise load, renewable output and residual load from the same information set. Reflect dated outages, simplified hydro/reservoir availability and available cross-border supply in the stack. Use two segments of different steepness to explain when the same net-demand revision has different price implications. Show a no-update baseline and state the conditions under which wind or PV conversion saturates. Keep numerical-model dynamics outside this worked case. DWD documentation distinguishes model runs and ensemble output products but provides no proof of receipt by an individual trader. [DWD ICON output documentation, section 13.4](https://www.dwd.de/SharedDocs/downloads/DE/modelldokumentationen/nwv/icon_d2/icon_d2_dbbeschr_aktuell.pdf?nn=344870&view=nasPublication)

### C-03 · MAJOR · A forecast task matrix belongs before model choice

**Lessons:** P06.C01.L01–L03, P06.C02.L04, P07.C04.L01–L04, P13.C03.L01–L02.

P06.C01.L01 distinguishes scalar and curve targets, but its example compares two origins without explicitly separating one-step, multi-step, single-origin auction curve, later intraday refresh and retrospective explanation. A next-transaction target can have a valid origin and still say little about execution at size. A neighboring day-ahead cleared result may become a legitimate intraday feature after release and remain forbidden for a pre-gate DA forecast.

Add a task matrix at P06.C01.L01 with a target definition, decision deadline, information boundary, output shape and baseline per row. Distinguish a forecast from an after-the-fact explanation. Use persistence or seasonal naïve for the task where available, and quote/no-trade references where the decision is execution. In the cross-zone case, align by information time as well as delivery and record if a panel is removed by staggered publication. Treat physical-flow, scheduled-exchange and cross-zonal-capacity targets separately. Evaluate native hourly and quarter-hour targets in their applicable regimes. State any aggregation estimand and preserve energy and units.

### C-04 · MAJOR · Specify the model family, objective and comparison budget before adding variants

**Lessons:** P07.C02.L03–L04, P07.C03.L02–L04, P07.C05.L02–L04.

P07.C02.L03 names three boosting implementations and P07.C02.L04 names four interpretability approaches. P07.C03 compresses recurrence, gates, causal convolutions, residual-basis architecture, attention and pretrained variants into three lessons. Breadth introduces cognitive load where the reader still needs to see one model from objective to evaluation.

Give each lesson one worked mechanism and use compact comparisons for neighboring methods. Keep the package configuration comparison in the planned companion and compare under equal information, test dates and declared tuning/compute budgets. For each family, show inputs, output shape, objective, one controlling hyperparameter, confusion risk, simpler benchmark, diagnostics and a regime in which the simpler model may be preferred. Put advanced architecture detail into companion material without changing lesson IDs. Treat unverified pretraining coverage as unknown. Require model version, cutoff evidence and a temporally independent evaluation period to make any out-of-sample claim.

### C-05 · MAJOR · Quantile regression averaging needs its own operation

**Lesson:** P08.C01.L03. **Prerequisites:** P08.C01.L02 and P07.C05.L01.

The plan introduces quantile regression averaging (QRA), but the required treatment computes a weighted quantile combination and an empirical ensemble CDF. The QRA paper fits conditional quantiles using a pool of component *point forecasts* as regressors. Its study concerned hourly day-ahead PJM prices in a historical sample. That setting does not establish modern DE-LU performance. Put the operations side by side and train the QRA combination on available past out-of-fold forecasts or a held-out calibration window. Keep weighted marginal-quantile pooling and the mixture CDF as distinct objects. The reader should identify the input and output of each method. [Nowotarski and Weron, original QRA paper, sections 2 and 3.3](https://doi.org/10.1007/s00180-014-0523-0)

### C-06 · MAJOR · Capstone demo specifications stop at outlines

**Lessons:** P13.C03.L01–L04, with P13.C03.L05 as the integration point.

Each demo is presently a request to outline a companion, even when a testable offline fixture is central. Give each track a smallest executable acceptance replay and a documented bad input that should fail. Share zone, product, delivery interval, timestamp and vintage fields across tracks. Specify target, action cutoff, operational baseline and statistical score. Add net P&L/regret for trading or service and equivalent-output cost for industry. Capstone A replays matched holdouts, B tests a staggered release, C tests a locked award plus low state of charge, and D verifies a production-constrained schedule and counterfactual. P13.C03.L05 consumes their common event records. Optional empirical expansions must state source permissions, historical availability and evidence scope separately.

### C-07 · MINOR · Assess probabilistic dependence at a decision boundary

**Lessons:** P08.C02.L03–L04, P08.C03.L03–L04.

The pairing example establishes why identical marginals can give different ramps. Make one downstream outcome check observable as well. Two two-period scenario sets can share both price marginals but differ in whether a spread clears a battery's loss-adjusted threshold. Apply the same policy or pre-committed action to both, report a marginal and a dependence-sensitive check, and state the reduction rule for preserving a commercially material rare path.

## Chapter diagnostics

| Chapter | Strongest planned evidence | Main remaining design test |
|---|---|---|
| P04.C01–C03 | Vintages, licensing, source validity, explicit time fields | Make receipt and maturity causal in the fixture. |
| P06.C01–C02 | Baselines before model complexity, scalar/trajectory distinctions | Tie identical targets, origins and cutoffs to every comparison. |
| P06.C03–C04 | Structural-to-statistical comparison and dependent testing | Propagate a weather revision into a commercially explained price update. |
| P07.C01–C03 | Temporal validation, one-step residual and attention examples | Demonstrate rejection of contamination and limit family breadth. |
| P07.C04–C05 | Different market clocks, transfer and governance | Test negative transfer on a genuine time holdout. |
| P08.C01–C03 | Proper scoring, intervals, copulas and economic value | Correct QRA and require a decision-level joint-dependence check. |
| P13.C03 | Four aligned application tracks | Replace outline-only specifications with a minimum replay test. |

**Review recommendation:** Requires targeted revisions. C-01 is an approval blocker at curriculum level. The chapter structure can accommodate the remedies without moving or splitting lessons.
