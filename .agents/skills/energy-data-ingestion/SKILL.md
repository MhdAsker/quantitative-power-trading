---
name: energy-data-ingestion
description: Ingest one authorized electricity or weather series with immutable raw provenance.
---

# Energy Data Ingestion

**Inputs.** The provider product, source documentation, access entitlement, intended use and target acquisition period.

**Context.** DATA_POLICY.md, DATA_LICENSING_POLICY.md, DATA_SCHEMA.yaml, research/dataset-register.yaml.

**Procedure.** Check source rules and rights for the exact series, then capture permitted payload bytes and a receipt. Preserve raw checksums and map vendor columns, timestamps, product and units through an explicit adapter.

**Output and quality.** Acquisition or local fixture plus versioned dataset manifest. Check release, first qualifying receipt, retrieval, raw bytes and transformations separately. Use the injected transport with a local fixture for CI.

**Scope and completion.** Follow AGENTS.md and the authorized phase or lesson boundary. Stop retrieval if the entitlement or scope is unclear. Close the task after the payload is validated or the access blocker is recorded.
