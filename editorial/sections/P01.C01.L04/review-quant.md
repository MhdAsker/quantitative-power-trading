# Independent lesson review · P01.C01.L04

Reviewer `p09_final_science` · writer `codex-editor` · 2026-12-20

Reviewed manuscript normalized SHA-256 `65aa51953c9d12fbd3d1890431f768174a18215fa4e83c3f8dadf97bc3575dd8`, figure raw SHA-256 `e146cf22625e38b17a587b416058cd1563fcec73cf499927f8b1fcf25ba6c437`, and the three exercise solutions.

| Route | Verdict | Independent check |
|---|---|---|
| `domain` | Revise | The quarter-hour versus instantaneous distinction and the battery necessary power bound are correct. The industrial exercise needs a consistent operating range. |
| `mathematics_statistics` | Revise | Exact fractions verify the hour totals, peak values, main shift, exercise 1, and all figure heights. The 0.25 MWh in exercise 3 is a headroom bound and its attainability depends on the allowed process operating range. |
| `pedagogy_continuity` | Revise | The chapter advances naturally from metering and frequency to a timed capacity check. The reader needs an explicit distinction between inheriting a boundary convention and reusing a site. Exercise 3 needs an operating point consistent with the body. |
| `editorial` | Pass | The central contrast between summed energy and peak power is sustained across prose, formula, illustration, procurement example, code, and exercises. L04-Q-02 is a local precision fix. |
| `computational` | Pass | Extracted and ran the exact manuscript listing. It printed `Energy (MWh): [4.0, 4.0]` and `Peak (MW): [6.0, 4.0]`. The checked-in companion comparison passed via `uv run --locked --all-groups python -m pytest -q tests/test_lesson_p01_c01_l04.py`. |

| ID | Route | Severity | Finding and recommended revision |
|---|---|---|---|
| L04-Q-01 | `domain` | Major | The main example gives 2 and 4 MW as process operating options. At 1 MW of receiving headroom, neither option is feasible if those are discrete states, so 0.25 MWh is only a headroom bound under that reading. Specify that process power can vary continuously from 0 to 4 MW. The existing schedules remain feasible and the exercise can then attain the stated 0.25 MWh. |
| L04-Q-02 | `pedagogy_continuity` | Minor | The delivery-profile definition describes the connection as the same site connection established in L02. L02 teaches the metering convention on different illustrative cases. Describe one declared grid connection using the L02 convention. |

I independently multiplied each mean by one-quarter hour using exact rational arithmetic. Profile A gives `0.50, 1.50, 0.50, 1.50 MWh` and B gives four `1.00 MWh` amounts. Both sum to 4 MWh, with peaks of 6 and 4 MW. Each process pair uses 1 MWh before and after the shift. Adding fixed demand of 2 MW to process profiles `0, 4, 0, 4` and `2, 2, 2, 2` recovers the site profiles exactly. SVG interval widths are 55 units and the 2, 4 and 6 MW heights are 46, 92 and 138 units, giving a shared scale of 23 units per MW and equal total bar areas. Exercise 1 gives `1, 1, 0.75, 1.25 MWh` and an inclusive 5 MW quarter-hour peak. The reference battery's 1 MW grid-facing limit bounds delivery to 0.25 MWh in a quarter. That is half of the 0.50 MWh needed for the full reduction from 6 to 4 MW. Sufficient usable stored energy is a separate condition for attaining the battery's bound. [Reference case parameters](../../../CASE_STUDY_CONFIG.yaml)

## Independent recheck · 2026-12-20

Reviewer `p09_final_science` verified revised manuscript SHA-256 `787afb07c47933c0eee7e098ecba7dea9667596d1f58bfb4f5061d4035c307ea` and the associated exercise solutions.

| Route | Verdict | Recheck |
|---|---|---|
| `domain` | Pass | L04-Q-01 is resolved. The process mean can take any value from 0 to 4 MW in an eligible quarter, giving a feasible operating point at 1 MW when the site has 1 MW of headroom. The battery check still uses only the grid-facing power bound and the stated stored-energy condition. |
| `mathematics_statistics` | Pass | Exercise 3 can allocate 1 and 3 MW of process power across quarters 1 and 2. That yields 3 and 5 MW at the grid meter and preserves the pair's 1 MWh of process service. The 0.25 MWh shift stated in the solution is attainable. |
| `pedagogy_continuity` | Pass | L04-Q-02 is resolved. L04 applies the L02 boundary convention at its own declared connection. The fractional shift in exercise 3 now uses an operating point allowed by the worked example. |
| `editorial` | Pass | The revision makes the modeling assumptions explicit at the relevant calculation, and the chapter sequence retains its progression from units to boundaries, balance, and timed feasibility. |
| `computational` | Pass | Re-executed the listing from the revised manuscript. It printed `Energy (MWh): [4.0, 4.0]` and `Peak (MW): [6.0, 4.0]`. The dedicated companion comparison passed again. |

Both findings are resolved. [Combined continuity audit](continuity-audit.md)
