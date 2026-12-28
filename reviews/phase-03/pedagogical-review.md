# F · Pedagogical and textbook review

Managing editor role pass and separate read-only peer review against the Phase 02 baseline, 2026-11-28. Independent reviewer `pedagogical_review` confirmed F-01–F-04, identified F-06–F-08 and rechecked the revised sequence.

## Strengths

The sequence brings readers from physical units through market access and decision time before fitting models. Probability precedes uncertainty, tail-risk measurement precedes risk-aware optimization, and physical constraints precede asset scheduling. The four capstones have distinct outcomes. Every lesson plans an example and an assessment, with explanations for omitting Python where appropriate.

## Findings

| ID | Severity | Scope | Finding and correction |
|---|---|---|---|
| F-01 | MAJOR | P09.C03.L04, P10.C04.L04, P13.C02.L02 | P&L attribution ends in a dead branch despite the platform needing reconciliation. Make attribution feed the optimization-guided replay and carry its reconciliation artifact into the platform path. |
| F-02 | MAJOR | P01.C04.L03, P02.C03.L01, P06.C03.L01, P07.C05.L01, P10.C04.L03, P11.C01.L01 | Adjacent lessons frequently masquerade as conceptual requirements. The baseline graph has 316 direct edges, 97 transitively redundant, and reaches 17,789 of 20,100 possible earlier/later pairs. Drop demonstrably irrelevant dependencies, preserve ordered inventory, retain explicit expert-verified edges and defer a full graph minimization until the author can compare the cost of alternate reading paths. |
| F-03 | MAJOR | P03.C01.L04, P06.C03.L04, P07.C02.L03, P07.C03.L02–L04, P10.C04.L02 | Compound topics threaten depth. Teach a common mechanism and one reproducible comparison per lesson. Treat alternative package specifics and deeper architecture variants as linked companion coverage. Reserve graduate-level decision-focused derivations for an optional extension. |
| F-04 | MAJOR | P01.C01.L01, P05.C01.L01–L04, P05.C02.L01, P05.C04.L01 | The charter expects prior calculus, linear algebra and probability. The audit brief asks whether basic Python and introductory mathematics suffice. Add an entry self-check and explicit on-ramp, keep advanced annexes optional, and seek author approval for any formal change to the primary audience. |
| F-05 | MINOR | P01.C01.L01, P04.C02.L04, P08.C02.L03, P13.C03.L01–L05 | Generic objectives, figure plans and exercises give little protection against weak examples. Use concrete entry and exit checks, and establish shared availability, units and settlement fixtures across tracks. Exact theorem statements, runnable examples and exercise answers remain lesson-level gates. |
| F-06 | MAJOR | P01.C01.L01 | The required integration derivation has no early calculus prerequisite. Convert minutes to hours, multiply average MW by hours and sum energies in the core exercise. Integration can motivate a later extension. |
| F-07 | MINOR | P10.C02.L02–L03 | The LP dispatch exercise depends directly on integer logic. Link dispatch to LP, duality and physical flow. Preserve the integer edge for commitment. |
| F-08 | MINOR | P05.C02.L04, P05.C03.L01–L03 | Confidence and prediction intervals can be distinguished qualitatively before sampling. Put formal interval construction and coverage assumptions in inference. |

## Score interpretation

Use the 100-point chapter rubric for diagnostic review. Judge planned evidence, sequence and intended reader outcomes. A good score does not close a blocking finding. Assessing executability or the skill of an actual forecast requires a later artifact. The lesson journey records every lesson's entry conditions, example, educational treatment and intended handoff.

The peer counted 192 repeated intuition framings, while examples and competency descriptions were distinct. This is a drafting-specificity issue. The peer also found a scaling-window forward reference in the LEAR example. The revised lesson uses a local chronological split, mature labels and train-only scaling against persistence. Rolling-origin comparison remains in P06.C04.
