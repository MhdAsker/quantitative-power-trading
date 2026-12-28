# First-lesson readiness package

**P01.C01.L01 · Power, energy and units**

| Field | Verified project record |
|---|---|
| Chapter | `P01.C01` · Power, energy and continuous balance |
| Curriculum | `1.0.0-rc.1` · [Exact candidate fingerprint](curriculum-approval-package.md) |
| State | Planned. Curriculum approval and explicit one-lesson authorization remain pending. |
| Prerequisites | No prior curriculum lessons or formally introduced concepts. The treatment uses arithmetic and elapsed time. |
| Planned prose | 1,300–2,200 words |
| Canonical specification | [Lesson record](../../CURRICULUM.md#p01-c01-l01) · [Objectives](../../LEARNING_OBJECTIVES.md) |

## Objectives and boundaries

1. Convert quarter-hour average power into interval energy and reconcile meter units
2. Diagnose the misconception “power and energy are interchangeable” in the worked example.

The lesson introduces MW, MWh, kW, kWh and the interval mean. The concept registry assigns `power-energy` to this lesson and calls for distinguishing interval-average power, nameplate capacity and energy. The canonical `defers` list is empty. The specification makes integration an optional forward reference. Metering boundaries, generation/load reconciliation, balancing, wholesale products and battery mechanics have their own lessons. The immediate handoffs are `P01.C01.L02` and `P01.C04.L01`. [Concept ownership](../../CONCEPT_REGISTRY.yaml) · [Curriculum](../../CURRICULUM.yaml)

At a declared asset or measurement boundary, the lesson will convert minutes to elapsed hours by dimensional cancellation, multiply interval-average power by elapsed hours and sum energy over non-overlapping intervals. Use $P_{a,t}$ with its interval-mean convention stated explicitly, $E_{a,t}$ and $\Delta t_t$. The worked comparison should explain why a momentary observation or the equipment rating alone cannot identify interval energy, and why the same interval mean is consistent with different within-interval ramps. Keep the decision at the physical level by asking which volumes reconcile before making a comparison. [Notation](../../NOTATION.md) · [Code mappings](../../NOTATION_CODE_MAP.yaml)

## Proposed worked example and companion

| Planned step | Independent arithmetic and code reference |
|---|---|
| Compare equal dimensions | A 4 MW interval mean over 15 minutes gives 1 MWh or 1,000 kWh. A 500 kWh record over 30 minutes is 0.5 MWh and implies a 1 MW mean at the same measurement boundary. |
| Compare the declared 30-minute cases | An illustrative 4 MW mean over the original 30 minutes gives 2 MWh. If a revised scenario reports means of 4 MW and 2 MW in the two successive 15-minute intervals, the total is 1.5 MWh. Explicitly label the revised observation assumptions. |
| Exercise and edge case | Have the reader reconcile three unequal intervals. Check zero power over positive elapsed time gives zero energy and reject zero elapsed duration for an interval mean. |
| Original figure | Use two aligned strips of elapsed time with labelled intervals, mean MW, and interval MWh. Include the same measurement boundary, a synthetic caption and alternative text identifying the change between scenarios. |
| Focused snippet | Reserve one 5–30 line listing after the dimensional calculation. Multiply aligned MW and elapsed-hour vectors, check MWh and kWh outputs against the lab helper, then explain the result. Use `asset_power_mw`, `duration_hours` and `interval_energy_mwh` for the mapped quantities. Keep fixture and reference calculation offline. |

Phase 07 recomputed the four MWh values using exact rational arithmetic and ran the existing `power_to_energy` and `aggregate_energy_mwh` functions in the locked all-groups environment. They returned 1.0, 0.5, 2.0 and 1.5 MWh in the order above. The existing helper also returned 1,000 kWh and zero energy for zero power, and raised `ValueError` for zero elapsed duration. The proposed manuscript listing and figure await the authorized lesson. [Reference implementation](../../companion/src/qpt_lab/quantities.py)

## Research readiness

The project records `EVIDENCE_MAPPED` for this lesson. Source `SRC-0101`, BibTeX `bipm_si_2019`, and claim `CLM-0001` cover the watt as joule per second. The claim is independently confirmed in the register. A separate lesson evidence packet must cover the exact claims in the future draft and satisfy the curriculum's operator engineering documentation or established power-systems textbook requirement. [Coverage](../../research/COVERAGE.md) · [Official sources](../../research/source-parts/official.yaml) · [Claim register](../../research/claim-register.yaml)

I inspected these source sections for this readiness review on 2026-12-10.

- The BIPM *SI Brochure*, ninth edition, English version 4.01 (2026 update), Table 4 defines the watt and joule, Table 7 gives the SI prefixes, and Table 8 gives the accepted minute and hour unit conversions. The accessible edition supports the dimensional arithmetic. [BIPM edition and English text](https://www.bipm.org/en/publications/si-brochure/)
- Bundesnetzagentur's SMARD article defines electrical power and energy and distinguishes megawatts from megawatt-hours in the German electricity reporting context. Cite the explanatory passage for that distinction. A specific product, interval dataset or delivery rule would need its own dated source and scope. [SMARD · Energy and power](https://www.smard.de/page/en/wiki-article/6080/203918/energy-and-power)
- National Grid Electricity Distribution's May 2026 network development methodology glossary identifies MWh as electrical energy. It is an accessible European network-operator engineering source for the physical unit. Its local network and reporting conventions are outside this lesson's German application. Admit it to the lesson record if used. [Network Development Plan · Glossary, PDF page 49](https://dso.nationalgrid.co.uk/downloads/15146/ndp-2026-introduction-methodology.pdf#page=49)
- OpenStax *University Physics*, Volume 1, §7.4, Eq. 7.10 defines interval-average power from work and elapsed time. The same passage applies the rate to energy transfer. This is supplementary physical theory for the arithmetic. [OpenStax · Power](https://openstax.org/books/university-physics-volume-1/pages/7-4-power)

The physical lesson can use synthetic inputs with a declared interval basis. Source verification for new claims and canonical evidence approval are Phase 08 stage gates once that lesson is authorized. There is no live-data dependency for the proposed example.

## Gates and handoff

| Review or validation | Required check |
|---|---|
| Domain and mathematics | Review electricity quantities, measurement boundary, implied averages, unit cancellation, aggregation and the example and exercise by independent calculation. |
| Pedagogy and continuity | Check the two objectives, arithmetic entry, concept ownership, prerequisite-free explanation and forward references. |
| Computation | Execute the exact displayed listing from its source, reproduce outputs, and check unit conversions, elapsed durations and the indexed interval alignment. Validate the snippet record and companion link where used. |
| Citations and evidence | Match each sourced claim to the inspected passage and bibliography entry. Verify the source candidate and the operator-use claim before drafting. |
| Editorial and publication | Assess reader flow and the explanation of the misconception, then render and inspect the lesson, equations, figure, locators, code/output, exercises and navigation. |

Direct physics/domain, mathematical, pedagogical/continuity, citation, computation, editorial and publication checks apply to this plan. Forecasting, trading/risk, BESS and industrial specialist passes apply if substantive changes introduce those scopes and have been authorized. No manuscript file or production evidence packet was prepared in Phase 07.

**Before work starts**, record the author's approval of the exact curriculum and a separate Phase 08 authorization for `P01.C01.L01`. Then assemble the focused context, complete the source and plan gates, and run the [lesson production workflow](../../.agents/skills/lesson-production/SKILL.md) for this lesson. Return the resulting lesson for its own human approval.
