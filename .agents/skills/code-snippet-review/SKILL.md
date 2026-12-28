---
name: code-snippet-review
description: Independently review scientific reference code or verify a displayed Python listing and its claimed output.
---

# Code Snippet Review

**Inputs.** Authoritative code or source Qmd, permitted fixtures, expected quantities and author identity.

**Context.** CODE_POLICY.md, NOTATION_CODE_MAP.yaml, COMPUTATIONAL_TESTING_POLICY.md and REVIEW_POLICY.md.

**Procedure.** Run the referenced code in the locked environment. For a registered listing, use its authoritative source and compare actual output. Review names, units, eligibility and edge cases, and reconcile quantitative changes with an independent calculation.

**Output and quality.** Reproducible review record with command, execution result, scope and findings. Track whether a dependency, seed or fixture came from outside the listing.

**Scope and completion.** Follow the section and calibration boundaries in AGENTS.md. Block inaccurate outputs or decision-time leakage. Complete when code and prose agree, or the execution limitation is documented.
