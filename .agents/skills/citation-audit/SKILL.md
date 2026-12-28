---
name: citation-audit
description: Audit claim-to-source coverage, citation fidelity, and BibTeX integrity for one section. Use after substantive drafting and before approval.
---

# Citation Audit

Run `python scripts/validate_citations.py`, then inspect meaning rather than syntax alone. For every material definitional, institutional, empirical, historical, or method-performance claim, locate its evidence-packet row and inspect the source passage. Check that citations support the precise scope, qualifiers, and dates in prose.

Run `python scripts/validate_bibliography.py` and `python scripts/validate_claim_evidence.py`. Use `citation-verification` for bibliographic identity and `claim-evidence-audit` for support. Check stable identifiers, locators, source versions, dataset and software versions, access depth, and evidence attached through `templates/research-note.md`. Flag abstract-only support, copied phrasing, inaccessible evidence and uncited rule changes.

Record findings in the review report. Never create plausible-looking metadata to clear a validation error; remove or block an unsupported claim.
