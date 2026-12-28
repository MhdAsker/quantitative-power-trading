# Independent authorial voice review

Reviewer `p05_sample_review` · 2026-12-02 · Initial four editorial calibration samples. The sample author and reviewer are separate. This report covers sustained prose, terminology, decision-making and the integration of examples. Publication design and formal lesson authorization are separate reviews.

## What the samples establish

Each sample opens on a concrete operation. The plant decides whether to generate an increment, the forecaster needs a historical comparator, the battery operator chooses whether to move energy, and the plant scheduler selects a feasible production time. The prose presents assumptions near equations and moves from examples to a consequence and an exercise. Paragraphs carry the principal explanation, and the callouts fit defined teaching functions. The battery and industrial samples independently recalculate to their displayed results. [Battery review](bess-exposition-review.md) · [Industrial review](industrial-flexibility-exposition-review.md)

## Located findings

| ID | Severity | Sample and revision |
|---|---|---|
| P05-VOICE-01 | Minor | Market economics, first paragraph after the marginal-cost equation. Remove “a second time” from the maintenance explanation. A per-electrical-MWh maintenance cost needs zero fuel-to-output conversions. |
| P05-VOICE-02 | Minor | Market economics, paragraph after the chart. The figure displays levels. To discuss sensitivity, add the change in fuel contribution for a one-unit change in fuel price at fixed efficiency, or describe the relative sizes shown by the figure. |
| P05-VOICE-03 | Minor | Forecasting, opening definition of the clock. Say that the UTC delivery index and issue hour use the same time reference. This avoids giving “origin” two meanings in the same paragraph. |
| P05-VOICE-04 | Minor | Forecasting, receipt discussion and listing. Say that the illustrated program stops when a historical input is late. A forecast evaluation must still specify how to record missing predictions and compare matched delivery slots. |
| P05-VOICE-05 | Minor | Forecasting, closing decision paragraph. Replace the unspecified suggestion to defer a purchase with a comparison of buying now and later for the same delivery slot and quantity. State the need for the current executable price, later feasible execution and associated costs. |
| P05-VOICE-06 | Major | Battery, closing paragraph. Name when the decision is made, which prices are known, and when separately contracted energy is delivered. “Immediate execution” compresses the commercial timeline. |
| P05-VOICE-07 | Major | Industrial flexibility, worked example title and listing bridge. Use “illustrative energy prices” for an energy-only exercise. A tariff or contract represents additional terms that could change the schedule comparison. |
| P05-VOICE-08 | Major | Forecasting, cited benchmark after the listing. In the published article, §5.4.2 and Eq. (10) define relative MAE. The accompanying discussion adopts the same hour seven days earlier as its benchmark. The fixture shares this seasonal pattern. Distinguish the fixed UTC grid and arrival check, along with the different data and purpose. [Published version, pp. 11–12](https://pure.tudelft.nl/ws/files/90920037/1_s2.0_S0306261921004529_main.pdf#page=12) |

## Exercise spot checks

- **Market economics.** The 42 EUR/MWh fuel price gives a fuel component of 70 EUR per electrical MWh and a total of 99 EUR/MWh. A 95 EUR/MWh sale gives a contribution of −4 EUR for the additional MWh at the stated boundary.
- **Forecasting.** A receipt at hour 157 falls after the hour-156 issue time. Target slot 169 therefore loses its historical value. An unannounced deletion of only that slot changes this baseline's mean absolute error from 5 to 4 EUR/MWh and changes the evaluation sample, so the two scores no longer measure the same set of deliveries.
- **Battery.** With the stated 3 EUR increment in fixed charges, 0.9025 MWh of sales must pay for 43 EUR. The threshold is about 47.65 EUR/MWh.
- **Industrial flexibility.** With a site cap of 1.10 MW, process loads of 0.80 and 0.20 MW meet the deadline. The cost is 94 EUR, giving 18 EUR modeled savings relative to the feasible baseline.

**Initial verdict.** The samples support the proposed textbook register after targeted revisions. Prioritize language that distinguishes physical flows and decisions from modeled prices, procurement terms and realized outcomes. These editorial findings complement the mathematical and publication checks.

## Independent recheck after revision

| Finding | Disposition |
|---|---|
| P05-VOICE-01 and P05-VOICE-02 | Resolved. Maintenance enters in output units and the effect of a one-unit fuel-price change follows from the model at fixed efficiency. |
| P05-VOICE-03 through P05-VOICE-05 | Resolved. Issue time is measured on the stated UTC grid. The listing's stop condition is distinguished from a coverage-reporting evaluation. The trading interpretation holds delivery and quantity fixed. |
| P05-VOICE-06 and P05-VOICE-07 | Resolved. The battery opening and closing prose place the decision, trade and delivery in sequence. The industrial example uses energy prices and identifies the omitted terms that can change the comparison. |
| P05-VOICE-08 | Resolved. The article locator points to §5.4.2 and Eq. (10). The prose identifies the same-hour weekly benchmark and describes how the sample implements it on an explicit UTC grid with a receipt check. |

**Disposition.** The revised prose is suitable for provisional calibration. The published manuscript still requires lesson-specific editorial review and approval.
