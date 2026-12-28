# Research library

The initial library is mapped provisionally to curriculum candidate `1.0.0-rc.1`. The formal project status remains in [PROGRESS.yaml](../PROGRESS.yaml). Research readiness in this library concerns evidence handling. Lesson authorization follows the editorial ledger.

The [Phase 04 readiness report](../reviews/phase-04/final-research-readiness-report.md) records the current inventory, independent audit and continuation order.

The [source register](source-register.yaml) indexes source records by collection. Edit the listed collections and maintain stable IDs and citation keys. The [claim register](claim-register.yaml) records scoped statements and exact passage locators. The market document, rule and dataset registers carry version and usage boundaries. Original notes retain the source version, access depth, reviewer and observation date.

Run `python scripts/generate_research_map.py --write` after changing the registries or curriculum. Edit the source and claim records and the [research queue](research-queue.yaml) to correct the resulting map. The generated [lesson map](lesson-research-map.yaml) and [coverage report](COVERAGE.md) report direct links, domain leads and outstanding lesson questions. `python scripts/validate_research.py` validates the library offline.

## Status and revision conventions

- **Metadata verified** means the publication identity was checked against a publisher, institution or equivalent authoritative record. **Full text** means substantive source passages were accessible and inspected at the listed locators. It does not imply a cover-to-cover reading. Abstract-only and metadata-only records indicate smaller scopes.
- A source can be bibliographically ready while a specific claim is still pending. Approval applies at claim level. It records a different reviewer, exact source and locator, market and period, assumptions and limits.
- URL retrieval, publication, effective date and rights each describe separate facts. Leave unknown dates or rights explicit and queue the decision. Retain the former source or rule version and scope when a new one supersedes it.
- Metadata may be registered for inaccessible material. The citation policy controls what that material supports. The repository stores original notes and links. Commit full texts or data only when the intended redistribution is permitted.
- The final date in a rule interval is exclusive. A verified rule requires an effective start date and a document valid for that scope. A pending rule row is a retrieval task.

## Editorial responsibilities

The coordinator sets chapter priorities and assigns a discovery agent. Paper, market and quantitative specialists inspect the version and extract claims. The citation auditor independently checks metadata, passage support and permissions. The research integrity editor reconciles reviews, records disagreements and controls approval. The author authorizes phases and individual lesson work.
