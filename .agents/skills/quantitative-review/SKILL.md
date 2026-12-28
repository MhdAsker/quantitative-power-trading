---
name: quantitative-review
description: Independently audit mathematics, units, data logic, code, models, and numerical results for one section. Use during substantive review of quantitative content.
---

# Quantitative Review

Trace each derivation, dimensional identity, sign convention, optimization constraint, and statistical claim. Re-run committed code in a clean environment when feasible. Check temporal splits, information availability, revisions, leakage, baselines, metrics, uncertainty, seeds, solver status, tolerances, and edge cases.

Compare symbols with `NOTATION.md` and computed claims with source data and artifacts. Distinguish a conceptual illustration from empirical evidence. Record a minimal counterexample or reproduction step for every blocking or major finding.

Use `REVIEW_POLICY.md` to select the mathematics, statistics/ML, optimization, BESS, industrial flexibility and code roles. Record only the applicable scopes in `templates/lesson-review.md`, with any scoping or independence limits. Send substantive issues to revision.
