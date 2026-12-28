---
name: computational-reproducibility
description: Run or independently review a bounded experiment, its environment and artifacts.
---

# Computational Reproducibility

**Inputs.** Versioned protocol, dataset manifest, command, scope and expected outputs.

**Context.** ENVIRONMENT.md, EXPERIMENT_POLICY.md, COMPUTATIONAL_TESTING_POLICY.md and experiments/experiment-schema.yaml.

**Procedure.** Install from the lock. Verify input versions and hashes, run the protocol with a fresh ID, independently reproduce important outputs and check artifact hashes, execution receipts, dependency versions and local assumptions.

**Output and quality.** Completed immutable run records or a review manifest with exact failure and test counts. Keep synthetic runs offline and separate from empirical evidence. Open exact source configurations for discrepancies.

**Scope and completion.** Follow AGENTS.md and the authorized phase or lesson boundary. Do not treat incomplete outputs or skips as passed verification. Complete when results and provenance match or documented blockers remain.
