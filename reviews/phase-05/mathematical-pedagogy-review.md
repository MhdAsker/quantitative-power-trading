# Independent mathematical pedagogy review

Reviewer `p05_pedagogy` · 2026-12-02 · Editorial calibration against curriculum candidate `1.0.0-rc.1`

I wrote Phase 05 exposition standards. `p05_calibration` authored the four sample sources, and `p05_publication` produced the chart. The review compares the samples' reasoning with their stated assumptions, canonical notation and teaching sequence. These are isolated samples. Applicability to any future lesson requires its authorized plan and prerequisites.

| Sample | Mathematical and pedagogical check |
|---|---|
| [Electricity economics](../../editorial/calibration-samples/sample-market-economics.qmd) | The operating decision motivates the distinction between fuel input and electrical output. The derivation puts the two fuel-based terms on the same electrical denominator and adds electrical variable maintenance after conversion. The worked example, chart and clearing-price caveat support that distinction. |
| [Statistical forecasting](../../editorial/calibration-samples/sample-statistical-forecasting.qmd) | The baseline uses a complete UTC hourly grid, known target slots and an explicit receipt cutoff. Later target observations enter the score only. The DST paragraph bounds use across local clock changes. The exercise tests information availability directly. |
| [Battery dispatch](../../editorial/calibration-samples/sample-bess.qmd) | Grid-side powers and stored energy are distinguished. The discharge term divides by the efficiency and the equal-terminal-energy comparison isolates the gross energy spread. A constant-power interval makes the state trajectory affine in this model, so boundary checks suffice within it. |
| [Industrial flexibility](../../editorial/calibration-samples/sample-industrial-flexibility.qmd) | Process power and whole-meter power have separate constraints. The process energy equality encodes specific service only under the fixed-throughput assumption. The tariff is a variable procurement price available at the choice, and the exercise adds a binding meter limit without requiring a future optimization lesson. |

| Finding | Severity | Required correction and disposition |
|---|---|---|
| MP-01 · Symbol collision | Minor | Forecast sample used `m` for the seasonal lag, already the market or product index in the book. Revised source defines a distinct weekly lag, `k_{\mathrm{week}}`, and uses it consistently. Verified closed. |
| MP-02 · Conditional opening | Minor | Battery text attributed the return of less energy only to restoring the opening state. Revised opening conditions the loss on both conversion losses and equal opening and closing energy. Verified closed. |
| MP-03 · Economic basis | Minor | Give the industrial objective's unit as EUR and distinguish its baseline process schedule from nonshiftable demand. Both revisions confirmed in source. Verified closed. |

The [worked example review](worked-example-review.md) records the independent arithmetic, exercise answers, source figure inspection and post-revision cell executions. I verified the wording and notation after the author revised the samples.

**Disposition · Pass for author review.** All three findings are closed in the inspected revisions. The review covers the mathematics and teaching progression of the provisional calibration samples.
