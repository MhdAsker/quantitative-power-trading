---
name: energy-data-validation
description: Validate canonical energy observations, timestamps, units, series identity and coverage.
---

# Energy Data Validation

**Inputs.** A versioned CSV or Parquet dataset, native interval grid, provenance and normalization record.

**Context.** DATA_SCHEMA.yaml, DATA_POLICY.md and NOTATION_CODE_MAP.yaml.

**Procedure.** Run the canonical energy data validator. Check half-open UTC bounds, DST, native product versions, null clocks, quality flags, revisions and duplicate keys. Evaluate coverage on the declared vintage set.

**Output and quality.** Validation output and specific data issues with series, interval, and revision IDs. Match units to physical meaning. Preserve missingness and do not infer availability from archive coverage.

**Scope and completion.** Follow AGENTS.md and the authorized phase or lesson boundary. Reject ambiguous time, unknown required fields or unit mismatches. Finish when each material record passes or is isolated with an explanation.
