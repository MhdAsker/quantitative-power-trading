# Independent recheck · Domain, mathematics and computation

| Field | Record |
|---|---|
| Lesson and stage | P01.C01.L01 · Power, energy and units · Revised manuscript |
| Normalized manuscript SHA-256 | `5920cf178e8363e6daeb2bdfa97e56136325e590373588517f61dec6fed60a12` |
| Reviewer and date | `p08_math` · 2026-12-11 |
| Independent scope | Rechecked the final prose and exact executable listing, companion arithmetic and editorial exercise solutions. Authored no manuscript, code or ledger changes. |

| Role | Evidence | Verdict |
|---|---|---|
| `domain` | The initial half-hour estimate now explicitly assumes 4 MW throughout. It matches the figure's dashed reference and supports attributing the decrease to the second quarter. The signed-flow and pointwise-limit conditions remain correctly scoped. | Pass |
| `mathematics_statistics` | Checked the rate–duration identity and sign convention, and independently recalculated the three exercise solutions. The unequal durations yield 7 MWh over 1.5 h and a mean of $14/3$ MW. A 500 kWh record gives 500 kW over one hour or 1 MW over a half-hour. The offsetting flows in the zero-net solution are +0.25 and −0.25 MWh. | Pass |
| `computational` | Executed the precise listing extracted from the revised source and separately ran its exercise assertion. The listing printed `By interval: [1.0, 0.5] MWh` and `Combined: 1.50 MWh`. The assertions and companion arithmetic passed. The dedicated command `uv run --locked --all-groups python -m pytest -q tests/test_lesson_p01_c01_l01.py` reported 1 passed. | Pass |

**MATH-01 resolved.** The author's explicit constant baseline reconciles the prose with its illustration and with the inference about the second quarter. No unresolved domain, mathematics or computation findings.

## Final math layout recheck

Reviewer `p08_math` independently rechecked normalized manuscript SHA-256 `412e2119532615b4a699651622ef3272d46f662405b201a70e13a2818bb67470` on 2026-12-11. The inline mean definition, numbered interval-energy equation and shortened time conversion retain the same meanings, units and calculations. The separate product still shows 4 MW multiplied by 0.25 h equaling 1.00 MWh. The physical scenarios, exercise solutions and listing retain the verified assumptions and values. The exact final listing again printed `By interval: [1.0, 0.5] MWh` and `Combined: 1.50 MWh`. The dedicated pytest test reported 1 passed.

Final verdicts tied to this fingerprint are **pass** for `domain`, **pass** for `mathematics_statistics`, and **pass** for `computational`. MATH-01 remains resolved.
