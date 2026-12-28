# Independent research infrastructure review

Reviewer `p04_methods` · 2026-12-01 · Provisional curriculum candidate `1.0.0-rc.1`

## Scope and boundary

The research library keeps source identity, documentary authority, claim support, operational rule scope, and data rights in linked registers. The source manifest resolves four separately maintained intake files. Existing lesson IDs provide links to the curriculum candidate. The snapshot of `PROGRESS.yaml` showed Phase 03 awaiting human approval, curriculum status `candidate`, `active_section: null`, and empty `section_overrides`. The audit examined research infrastructure and its evidence without authorizing or editing manuscript prose.

The official sample showed dates for source publication, retrieval and operational effectiveness held separately. The document and rule registries retain pending states when operational dates or exact scope remain unknown. All five examined data records mark redistribution unknown and retain their access, timing and rights limitations. The research and references directories contained no PDF, CSV, Parquet or ZIP payloads in the inspected tree.

## Validation snapshot

| Check | Result during independent review |
|---|---|
| `python scripts/validate_market_rules.py` | Passed. It checks document links, effective dates and exact normalized scope overlaps. Authority, indirect scope overlap and claim entailment require editorial verification. |
| `python scripts/validate_claim_evidence.py` | Passed on the snapshot. It requires inspected direct evidence for verified claims and an independent reviewer for approved claims. The green check alone could not detect the semantically weak original source for `CLM-0004`. |
| `python scripts/validate_bibliography.py` | Initially flagged seven missing verified foundations entries. A later all-check run did not repeat these errors while the bibliography was being integrated. |
| `python scripts/generate_research_map.py` | Initially flagged two stale generated research views during active intake. Re-run after the final register changes. |
| `python scripts/validate_all.py` | The integrated run then flagged a stale `RESEARCH_MAP.md` and missing source trails for `SRC-0102`, `SRC-0113`, `SRC-0114`, `SRC-0117`, `SRC-0118`, `SRC-0119` and `SRC-0121`. These were snapshot findings while intake was being integrated. |

## Findings and disposition

| Finding | Severity | Required disposition |
|---|---|---|
| `P04-INF-01` | Major | Use one market-rule supersession field across the machine register, policy example, template and validator. The inspected register uses `supersedes`, while the validator reads `supersedes_rule_id`. Reject the old spelling after migration and exercise an invalid link in validation. Test a valid replacement separately. |
| `P04-INF-02` | Major | Require the integrated validation suite to pass on the final review snapshot. Complete any missing version trails with evidence of the version actually retrieved, preserve explicit unknown dates, and regenerate both research views and the curriculum’s research view. Preserve known unused-bibliography warnings while no lesson is active. |
| `P04-INF-03` | Minor | `CLM-0009` should point to Lago et al. §3.6 and Table 1 for the German sample and held-out period. Table 2 instead describes the naïve benchmark used to normalize accuracy. [Lago et al., final paper](https://arxiv.org/abs/2008.08004) |

The register separation and approval boundary pass the inspected snapshot. Final infrastructure acceptance remains conditional on rechecking the corrected rule contract, regenerated views and integrated validator. Scope verification, exact locator review and legal applicability remain assigned to independent editorial reviewers.
