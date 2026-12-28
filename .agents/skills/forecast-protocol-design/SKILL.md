---
name: forecast-protocol-design
description: Define one prospective forecasting comparison before fitting or tuning models.
---

# Forecast Protocol Design

**Inputs.** Authorized lesson or experiment, target, delivery horizon, origin, deadline, data vintages and benchmark.

**Context.** FORECAST_PROTOCOL.md, EXPERIMENT_POLICY.md and CASE_STUDY_CONFIG.yaml.

**Procedure.** Specify the native product and coverage, frozen test period, training and validation windows, rolling origins, fit label availability and tuning artifacts. Match all comparators before computing model scores.

**Output and quality.** Experiment protocol with immutable split boundaries, model budget, baseline and evaluation rules. Account for positive forecast lead and provider-specific clocks. Keep empirical and synthetic studies distinct.

**Scope and completion.** Follow AGENTS.md and the authorized phase or lesson boundary. Record unavailable evidence or unmatched coverage. Complete when another reader can reproduce which information enters each origin.
