# Author review · Power, energy and units

| Identity | Value |
|---|---|
| Lesson and chapter | `P01.C01.L01` · Power, energy and units · Chapter `P01.C01`, Power, energy and continuous balance |
| Approved curriculum | `1.0.0-rc.1` · SHA-256 `99060625be6f551cb8d7f4c859cb67294e1c0c2bd5ad605fb40dd6bcc6010061` |
| Author review | `ready_for_approval` |
| Reviewed manuscript | [Quarto source](../../../manuscript/chapters/p01-c01-l01-power-energy-and-units.qmd) · SHA-256 `412e2119532615b4a699651622ef3272d46f662405b201a70e13a2818bb67470` |
| Inspected HTML | [Private lesson preview](../../../artifacts/lesson-previews/p01-c01-l01-a3vpx13g/_preview/manuscript/chapters/preview-p01-c01.html#sec-p01-c01-l01) · HTML SHA-256 `dfeeb46249b170f0ea0604225d3d52127b0136abd5cb73f540ed1a0dd235eec2` |
| Evidence and calculations | [Approved plan](plan.yaml) · [Research packet](research-packet.md) · [Exercise solutions](exercise-solutions.md) |
| Figure and code | [Illustrative SVG](../../../manuscript/figures/p01-c01-l01-interval-energy.svg) · [Figure generator](../../../companion/lessons/p01_c01_l01/interval_energy_figure.py) · [Unit-aware companion](../../../companion/src/qpt_lab/quantities.py) · [Exact listing test](../../../tests/test_lesson_p01_c01_l01.py) |

## What this lesson teaches

The reader compares a quarter-hour mean injection of 4 MW with a half-hour amount of 500 kWh at a stated connection. The lesson derives interval energy by dimensional cancellation, checks when net direction can reconcile the readings and distinguishes interval averages from instantaneous limits. A separate two-quarter revision gives 1.00 and 0.50 MWh, for 1.50 MWh total and a 3 MW half-hour mean. A compact, independently executed NumPy listing reproduces the worked total. Three exercises cover unequal durations, energy versus power and a zero net mean.

The source packet grounds units in the BIPM standard, German reporting in Bundesnetzagentur's SMARD chart description and operator terminology in National Grid Electricity Distribution's methodology. The trading interpretation checks timing, direction and boundary before comparing meter volumes with positions. The lesson uses original illustrations and applies no dated market rule, battery dispatch model or industrial scheduling assumption.

## Reviews and verification

| Review or check | Outcome |
|---|---|
| Research before drafting | `p08_evidence` passed the exact evidence packet. [Signed review](research-review.md) |
| Domain, mathematics and computation | `p08_math` independently recomputed the worked quantities and exercise solutions and executed the exact listing. All three routes passed on the reviewed manuscript. [Recheck](recheck-quantitative.md) |
| Pedagogy, continuity and editorial | `p08_reader` checked both objectives, concept boundaries, scope and voice. Orientation, case separation, the idealized profile and exercise wording were corrected. [Recheck](recheck-editorial.md) |
| Citations and evidence | `p08_evidence` rechecked all three rendered citations, exact locators and bibliography. The generator capability is expressly hypothetical. [Recheck](recheck-citations.md) |
| Publication | `p08_publication` checked the private render in desktop and narrow Chrome views. The final render executed the listing and the split conversion fits the narrow viewport. The listing pane may need horizontal scrolling at narrow widths. [Publication review](review-publication.md) |
| Automated validation | `scripts/validate_all.py` passed with two informational registry warnings (67 bibliography entries uncited by the current manuscript and 9 undated living sources). The locked test suite returned 96 passed and 24 subtests passed. |
| Build | Quarto 1.11.9 built the private lesson with the code cell enabled and the root HTML as a publication-regression check. The private HTML was the author-review target. A PDF was outside this review. |

[Consolidated findings](findings.yaml) preserves corrections and independent dispositions. The lesson remains the sole active section while author review is pending. Public publication and the next lesson each require separate authorization.
