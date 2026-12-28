# Independent lesson review · P01.C01.L02

Reviewer `p09_quant`, independent from writer `codex-editor`. Review stage `in_review`, 2026-12-11. I inspected the actual manuscript, selected curriculum objectives, scoped plan, approved L01 handoff, figure and exercise solutions. Normalized manuscript SHA-256 `c247e3428c0aa5effacc65b7c9b287beff00469f75f275d900f95eb3b156d780`.

| Route | Verdict | Evidence |
|---|---|---|
| `domain` | Pass | The station, transfer branch and customer boundaries distinguish auxiliary use from electrical dissipation. The residual identifies dissipation under exhaustive transfers and zero net change of stored energy. The operational reading consistently separates measurement points from contractual settlement. |
| `mathematics_statistics` | Pass | At common intervals, the magnitude convention gives \(E_{\mathrm{out}}=E_{\mathrm{in}}-E_{\mathrm{loss}}\). I independently calculated 105−2=103, 103−3=100 and 105=2+3+100 MWh. The two stated ratios are approximately 2.91% on branch input and exactly 3% on delivered energy. Exercises independently yield a 4 MWh residual, a 1 MWh omitted withdrawal with known dissipation and 7 MWh factory import. The independent Python fraction and integer assertions passed. The curriculum omits an executable manuscript listing for this lesson. |
| `pedagogy_continuity` | Pass | The chapter advances from L01's interval and sign convention to a second, spatial dimension. Both objectives are assessed explicitly. The hypothetical local generation example tests the distinction between internal use and grid withdrawals within established concepts. The ending motivates within-hour balance without introducing frequency dynamics. |
| `editorial` | Pass | The opening establishes a concrete discrepancy and follows it through a diagram, a conservation account and an operational use. The distinction between a physical loss and a reporting residual persists through all of those contexts. |

| ID | Role | Severity | Location and finding | Recommendation |
|---|---|---|---|---|
| L02-Q-01 | `pedagogy_continuity` | Minor | Exercise solutions 2 and 3 explain the respective quantities but leave the requested ambiguity conditions and extra measured quantity implicit. | State when the branch residual is ambiguous in solution 2. In solution 3, name the additional same-hour on-site supply measurement and explicitly sum it with public-grid import. |
| L02-Q-02 | `domain` | Suggestion | The figure's downward loss arrow ends outside the dashed branch rectangle, which can read like an extra electrical port. | Put the arrow endpoint and loss label inside the branch or label the outward transfer as heat. |

No material defects. Bibliography and the rendered visual layout are assigned to separate review routes.

## Independent recheck · 2026-12-11

Reviewer `p09_quant`. The manuscript retains SHA-256 `c247e3428c0aa5effacc65b7c9b287beff00469f75f275d900f95eb3b156d780`. Exercise solution 2 now states when the branch residual is ambiguous. Solution 3 identifies the measured same-hour flow from on-site generation to the internal bus and reconciles 5 + 7 = 12 MWh under the stated assumptions. The revised SVG marks 3 MWh dissipated inside the dashed boundary. Its file SHA-256 is `b1d8bd4af84e08894065d357cafd6ac4aa523b1b5e6ee98e649d9b3c50d714f0`.

L02-Q-01 and L02-Q-02 are resolved. Domain, mathematics, pedagogy and continuity, and editorial verdicts remain pass for the exact manuscript.
