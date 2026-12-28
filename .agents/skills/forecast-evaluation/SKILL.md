---
name: forecast-evaluation
description: Review point, quantile, interval or joint-scenario forecast evaluation at matched origins and targets.
---

# Forecast Evaluation

**Inputs.** Forecast and realization records, explicit coverage mask, representation and scoring objective.

**Context.** FORECAST_PROTOCOL.md, NOTATION_CODE_MAP.yaml and EVIDENCE_POLICY.md.

**Procedure.** Align the keys and compare with a meaningful shared baseline. Evaluate dimensions, bias sign, tolerances and negative or zero prices. Check quantile order, interval calibration and joint path probability and alignment when applicable.

**Output and quality.** Metric output, coverage, tested edge cases and a scoped interpretation. Do not infer trajectory dependence from marginal statistics. Distinguish forecast error from decision value and document dependence treatment for inference.

**Scope and completion.** Follow AGENTS.md and the authorized phase or lesson boundary. Reject incompatible arrays, undefined denominators or unseen test-set changes. State which metrics and evidence support the conclusion.
