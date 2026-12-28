---
name: point-in-time-data
description: Construct or independently audit operational as-of features, labels and leakage boundaries.
---

# Point In Time Data

**Inputs.** Target series, native delivery key, decision and issue clocks, candidate rows and available receipt evidence.

**Context.** FORECAST_PROTOCOL.md, DATA_SCHEMA.yaml and MARKET_RULES.md.

**Procedure.** Freeze origin, choose exact timestamped series and filter admissible publications and first receipts. Select the eligible revision before applying its quality state. Probe late corrections, future observations, uncleared curves and reanalysis.

**Output and quality.** Information contract and targeted leakage-check results. Inspect label maturity, withdrawals and exact lag timestamps. Review archives for actual issue eligibility.

**Scope and completion.** Follow AGENTS.md and the authorized phase or lesson boundary. Exclude unsupported features and hold dependent claims. Complete when every model input is eligible or explicitly unavailable.
