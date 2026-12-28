# Author review · P01.C01.L04 · Delivery profiles and flexibility

**Status:** technically validated and pending individual author approval  
**Scope:** 1,392 whitespace-counted source-prose words, including headings and notation  
**Reviewed manuscript SHA-256:** `787afb07c47933c0eee7e098ecba7dea9667596d1f58bfb4f5061d4035c307ea`

[Private rendered lesson](../../../artifacts/lesson-previews/p01-c01-l04-m1vh0qfc/_preview/manuscript/chapters/preview-p01-c01.html#sec-p01-c01-l04) · [Manuscript](../../../manuscript/chapters/p01-c01-l04-delivery-profiles-and-flexibility.qmd) · [Plan](plan.yaml) · [Research](research-packet.md) · [Exercise solutions](exercise-solutions.md)  
[p01-c01-l04-delivery-profiles.svg](../../../manuscript/figures/p01-c01-l04-delivery-profiles.svg) · [quantities.py](../../../companion/src/qpt_lab/quantities.py)

## Learning objectives

- Distinguish equal-energy profiles and explain why shifting changes system needs
- Diagnose the misconception “equal total MWh implies equal capacity needs” in the worked example.

## Worked example and sources

The derivation multiplies each quarter-hour mean by elapsed hours and sums energy. A separate maximum gives the peak quarter-hour mean. The two original profiles both use 4 MWh, with peaks of 6 and 4 MW. The diagram and comparison table preserve interval order. The industrial illustration shifts 0.50 MWh within each permitted pair while preserving the assumed service. The storage illustration applies the reference battery's 1 MW grid-facing limit and checks the corresponding 0.25 MWh quarter-hour upper bound.

SMARD grounds the interval-basis interpretation, National Grid Electricity Distribution illustrates the engineering use of profiles, EEX supplies the flat-delivery terminology, and Bundesnetzagentur provides the flexibility characteristics. The asset cases are illustrative. Three exercises check a changed profile, a stated quarter-hour peak limit and a constrained receiving window. The NumPy listing returns `Energy (MWh): [4.0, 4.0]` and `Peak (MW): [6.0, 4.0]`.

## Review and validation

[review-citations.md](review-citations.md) · [review-publication.md](review-publication.md) · [review-quant.md](review-quant.md) · [Consolidated findings](findings.yaml)

All seven independent roles passed on the final revision. The major finding about feasible process modulation and the minor boundary-reference finding were corrected and rechecked. Repository validation passed with its two inherited warnings. The locked test suite returned 101 passed and 24 subtests passed. The Quarto 1.11.9 HTML run executed both chapter listings. Independent browser review checked the exact combined preview at desktop and 420-pixel widths. [Combined continuity audit](continuity-audit.md)

The private preview supports author review. Its inclusion here conveys no permission to publish.
