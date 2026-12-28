# Independent manuscript citation review · P01.C01.L01

Reviewer `p08_evidence` · writer `codex-editor` · 2026-12-11 · route `citation_evidence` · stage `in_review`

Reviewed manuscript `manuscript/chapters/p01-c01-l01-power-energy-and-units.qmd`, normalized UTF-8 SHA-256 `30b395155053128912d4ddc048a9d01a857611b864b7c6e43de2847a1e9efb5e`. **Verdict: pass with one minor source-traceability finding.** No market rule, reported empirical performance, live data or third-party figure enters this draft.

| Draft claims and references | Independent result |
|---|---|
| Watt, SI prefixes, minutes and hours | PE-01 and the June 2026 SI Brochure Tables 4, 7 and 8 support the definitions and conversion factors. The MWh/kWh relation follows with a common hour. The stable BibTeX key links to the publisher's ninth-edition page and DOI. [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure/) |
| German chart interpretation | PE-02 matches the public undated SMARD explainer. The text correctly limits its statement to the described charts and uses MWh for each quarter-hour. The illustrative conversion of 1 MWh in one quarter-hour to a 4 MW mean is a deduction. [SMARD Energy and power](https://www.smard.de/page/en/wiki-article/6080/203918/energy-and-power) |
| European engineering terminology | PE-03 accurately represents the glossary's unit definition at printed p. 48. It imports no British regulatory or network-planning practice into the German example. [NGED methodology report](https://dso.nationalgrid.co.uk/downloads/15146/ndp-2026-introduction-methodology.pdf#page=49) |
| Means, elapsed time, signed aggregation and comparison | PE-04 and PE-05 delimit the derivations and illustrative application. The manuscript states where the direction assumption matters, supplies the offsetting withdrawal, and labels the hypothetical power-cap test. The operational comparison is conditional reasoning rather than a claim about a market product. No independent dataset or permissions gap applies. |

| Finding | Severity | Proposed resolution |
|---|---|---|
| CITE-01 · “A generator rating of 4 MW is different again. It describes a specified power capability.” This asset-capability distinction is clear, but the externally grounded part currently has no linked source at its location, and PE-02 is scoped to the charts. | Minor | Either frame the 4 MW explicitly as an illustrative declared capability, whose relation to the measured amount follows from the exercise assumptions, or add the SMARD paragraph on installed generating capacity to the evidence and cite that paragraph. Avoid implying that an installed capacity specifies availability at any moment. |

Executed `scripts/validate_citations.py`, `scripts/validate_bibliography.py` and `scripts/validate_claim_evidence.py` in the locked all-groups environment. All passed. The citation tool reported 67 bibliography entries unused by the current manuscript. This review covers the evidence and source locators, with HTML citation display assessed by publication review.
