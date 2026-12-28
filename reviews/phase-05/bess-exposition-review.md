# Independent battery exposition review

Reviewer `p05_sample_review` · 2026-12-02 · Initial `sample-bess.qmd` · Case configuration 0.1.0. The sample author and reviewer are separate. The review covers the two-interval model, feasibility, cash and pedagogical scope. It records no asset, venue or trading approval.

## Independent reconstruction

| Quantity | Recomputed value | Basis |
|---|---:|---|
| Grid purchase | 1 MWh | 1 MW for one hour |
| Stored increment | 0.95 MWh | Grid input multiplied by efficiency |
| Boundary energy | 0.50, 1.45, 0.50 MWh | Both schedules begin and finish at 0.50 MWh |
| Grid sale | 0.9025 MWh | Stored withdrawal of 0.95 MWh multiplied by discharge efficiency |
| Gross energy cash flow | 32.20 EUR | Sale proceeds of 72.20 EUR less purchase cost of 40.00 EUR |
| Zero-cost break-even sale price | 44.32 EUR/MWh, rounded | Exact threshold is 16,000/361 EUR/MWh |
| Exercise with a 3 EUR fixed charge | 47.65 EUR/MWh, rounded | Exact threshold is 17,200/361 EUR/MWh |

The schedule uses one action in each hour. Grid charge power is 1 MW and grid discharge power is 0.9025 MW. Both are within the 1 MW limit. Stored energy varies linearly within an interval because power and efficiency are fixed. Its extrema are therefore reachable boundary states in [0, 2] MWh. The equal opening and closing energy makes the gross comparison with idle operation meaningful. Changing the terminal target may make holding infeasible or create a difference in the value of remaining inventory. A different comparison would then need a matched terminal target or a justified terminal valuation.

## Findings

| ID | Severity | Location and revision |
|---|---|---|
| P05-BESS-01 | Major | The final paragraph describes immediate execution despite delivery in two distinct hours. State the modelling assumption that both prices are given at the scheduling decision and both legs can be filled in full at those prices for their respective delivery intervals. If either price is unknown until delivery, the computed amount describes the stipulated path. |
| P05-BESS-02 | Minor | The paragraph after the gross cash calculation repeats the terminal equality without its economic purpose. Explain that equal closing inventory prevents the trade from gaining cash by drawing down energy already held at the start. |
| P05-BESS-03 | Minor | The introductory paragraph uses the purchase as the time reference for physical withdrawal. Distinguish the commercial purchase from charging at the grid connection during the specified delivery interval. |

The cited historical study compares a perfect-foresight optimization with a dispatch rule built from recent prices. The stated application supports a discussion of decision-time information. Its market, device assumptions and historical results are outside this synthetic sample's evidence boundary. [Sioshansi et al., §§2–3](https://www.cmu.edu/ceic/people/rsioshan/docs/pjm_arbitrage.pdf)

**Initial verdict.** Physical feasibility and all calculated values pass at the stated scope. Revise the timing of information, execution and delivery before editorial acceptance. The displayed amount is a gross energy-only model result. Claims about reserve, asset availability, revenue or profit would require additional evidence.

## Independent recheck after revision

The opening places charging at delivery. The example fixes both legs at scheduling for their respective delivery intervals, and the closing paragraph distinguishes a securable spread from hindsight. The example now gives the reason to match closing inventory. P05-BESS-01 through P05-BESS-03 are resolved. The original feasibility and cash calculations still apply, including the 47.65 EUR/MWh exercise threshold. **Disposition.** Ready for provisional editorial calibration within the stated assumptions.
