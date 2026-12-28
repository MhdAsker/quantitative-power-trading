---
lesson_id: P01.C01.L01
curriculum_version: 1.0.0-rc.1
research_status: submitted_for_review
researcher_id: codex-editor
verified_on: 2026-12-11
review_disposition: research-review.md
---

# Evidence packet · Power, energy and units

The [lesson plan](plan.yaml) asks what can be inferred from interval mean power and metered energy. Evidence supports the unit standard, German reporting usage and terminology from a European distribution operator. The arithmetic, rectangle representation and feasibility counterexample use original illustrations.

| Search on 2026-12-11 | Passages inspected | Selection |
|---|---|---|
| BIPM SI Brochure English version | Tables 4, 7 and 8 | Governing definitions and time conversion |
| Bundesnetzagentur SMARD explanatory article | Energy and power, paragraphs following the subtitle | German use of MWh for quarter-hour energy |
| National Grid Electricity Distribution network development methodology | May 2026 PDF page 49, printed page 48, glossary row MWh | Operator engineering use of the energy unit |

| ID | Claim and classification | Citation and exact locator | Scope and limitations |
|---|---|---|---|
| PE-01 | A watt is one joule per second. Kilo and mega denote powers of ten, and an hour is sixty minutes. Standard. | `bipm_si_2019`, English version 4.01, Tables 4, 7 and 8. | Units only. The relation between kWh and MWh follows by applying the same prefix factors with a common hour. |
| PE-02 | The German regulator's SMARD explainer describes its electricity generation and consumption plots as MWh per fifteen-minute interval. Official reporting example. | `bnetza_smard_energy_power`, “Energy and power,” paragraphs describing the charts and the interpretation of the y-axis. | Undated living explanation inspected 2026-12-11. It establishes how those plots are read. It supplies neither an auction rule nor a statement about every SMARD series or historical observation. |
| PE-03 | A European distribution operator's planning glossary identifies MWh as a measure of electrical energy. Operator engineering documentation. | `nged_ndp_methodology_2026`, May 2026, printed p. 48, MWh row. | Great Britain and the operator's own planning report. Use for unit interpretation only. |
| PE-04 | Mean power is interval energy divided by positive elapsed duration. Disjoint intervals at one boundary add in energy. A common mean can correspond to different power profiles. Definitions and derivation. | Author reasoning from the rate and common-unit definitions. The examples explicitly construct matching means. | No claim about sampling accuracy, a specific meter class, actual ramps or actual assets. |
| PE-05 | The revised synthetic quarter-hour inputs imply 1 and 0.5 MWh, for 1.5 MWh in half an hour. Illustrative calculation. | Recompute manually and from the exact Python listing, with a reference comparison to `qpt_lab.quantities`. | Original invented inputs. No historical calibration or empirical finding. |

## Verification and reuse

Source notes provide identity, access, scope and locator details. [BIPM](source-bipm.md) · [SMARD](source-smard.md) · [National Grid Electricity Distribution](source-nged.md)

The intended use is original paraphrase and uncopied arithmetic. No plots, market data or substantial text are reproduced. The article and planning report serve distinct reporting and engineering roles. No time-sensitive mechanics, regulated limits, cross-market comparability or empirical generalization is claimed. There are no market-rule register additions or dataset access requirements for this lesson. Independent passage and metadata review precede drafting.
