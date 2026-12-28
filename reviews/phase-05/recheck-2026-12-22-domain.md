# Phase 05 independent mathematical, computational and domain recheck

**Reviewed 2026-12-22 by `/root/phase05_recheck_domain`**, independent of the calibration author. Scope was the four current calibration sources in `editorial/calibration-samples/`, including their exercises and citations. These calibrations use illustrative assumptions. The results below apply to the source revisions identified by the raw-file SHA-256 digests.

| Calibration | Checks reproduced independently |
|---|---|
| Market economics | At 60% electrical efficiency, EUR 36/MWh fuel costs EUR 60/MWh electrical and emissions cost EUR 25/MWh electrical. Adding EUR 4/MWh electrical gives marginal cost EUR 89/MWh electrical and positive contribution EUR 6/MWh electrical at EUR 95/MWh. Exercise fuel at EUR 42/MWh fuel gives EUR 99/MWh electrical and contribution of −EUR 4/MWh electrical. The model describes a variable-cost stack with stated constraints and exclusions. |
| Statistical forecasting | Delivery slots 168–170 map to slots 0–2 at the 168-hour lag. The synthetic forecast is 54, 55 and 59 EUR/MWh and observed-minus-forecast errors are 8, −7 and 0 EUR/MWh. MAE is 5 EUR/MWh. Late or absent input is rejected, and an input available at origin is accepted. Moving slot 1 publication to 157 excludes delivery slot 169 at origin 156. The fixed UTC-hour lag is illustrative, with a stated daylight-saving limitation. |
| BESS | Charging imports 1 MWh and adds 0.95 MWh to storage. Delivering 0.9025 MWh subsequently removes 0.95 MWh from storage. State moves 0.50 → 1.45 → 0.50 MWh and the equal-terminal-state cycle yields EUR 32.20 gross energy cash flow. Break-even price is EUR 44.32/MWh and rises to EUR 47.65/MWh with the exercise fee of EUR 3. A 1.40 MWh energy cap rejects the illustrated schedule. |
| Industrial flexibility | Baseline and shifted profiles each deliver 1 MWh process energy by the deadline and use 1.60 MWh total. Energy procurement charges are EUR 112 and EUR 82, a EUR 30 difference, while peak rises from 0.80 to 1.30 MW. A 1.10 MW site cap rejects the shifted case. Exercise process power of 0.80 and 0.20 MW gives site power 1.10 and 0.50 MW, costs EUR 94, and saves EUR 18 on the energy component. |

## Evidence and pedagogical scope

- The market sample's residual-demand mechanism agrees with the conceptual argument and Figure 2 of Hirth. The calculation itself derives from declared pedagogical assumptions. It makes no claim about realized German prices or the rules of a named venue. [Hirth, 2013, author-hosted version of record](https://neon.energy/Hirth-2013-Market-Value-Renewables-Solar-Wind-Power-Variability-Price.pdf#page=2)
- The general seasonal naïve formula is supported by Hyndman and Athanasopoulos. I checked the journal text of Lago et al. §5.4.2, where the second listed naïve forecast is the same hour seven days earlier. The sample's locator, Eq. (10) and accompanying text, reaches the relevant passage. The equation itself defines relative MAE. Citing the second naïve forecast in §5.4.2 directly would be more precise. The issue is minor. [Forecasting: Principles and Practice, §5.2](https://otexts.com/fpp3/toolbox.html#some-simple-forecasting-methods), [Lago et al., 2021, version of record](https://doi.org/10.1016/j.apenergy.2021.116983)
- The battery discussion correctly uses the PJM study as a methodological example of separating a perfect-foresight benchmark from a historical-information strategy. The prices and battery results in the sample are illustrative and carry no inference about German revenue or reserve participation. [Sioshansi et al., §3, author full text](https://www.cmu.edu/ceic/people/rsioshan/docs/pjm_arbitrage.pdf#page=5)
- The industrial discussion accurately invokes a cement-industry study as an example of a process buffer that limits flexibility. The sample's operating window and energy requirement are synthetic. Its electricity procurement comparison is limited to the energy component, and the identified peak increase can change the ranking under a different tariff. [Summerbell et al., §2.3.2 and Fig. 3, publisher PDF](https://api.repository.cam.ac.uk/server/api/core/bitstreams/0ca8a8dd-ec64-4899-8c31-0817d722b4f4/content#page=6)

All four samples give a physical, economic or statistical reason for the formulation, define their quantities and units, and place interpretation after the calculation. Mathematical examples remain small enough for hand verification. The numerical variants provide direct checks of physical or information constraints. The forecasting exercise could strengthen interpretation by stating that a fair comparison scores methods on common eligible targets and reports coverage. The issue is minor. Current operational rules, live data access, and asset-level performance are outside the evidence scope. I did not render or assess layout in this domain review.

## Execution record

I used `uv run --locked --all-groups python artifacts/phase05-review-numerical.py` with Python 3.12.3. The ignored scratch harness extracted and executed each exact Python block in its own bounded `python -I -B -c` process, checked its output against independent calculations and made targeted input substitutions. All three code blocks and all six boundary probes passed. The three listings have 20, 20 and 22 nonblank code lines, excluding Quarto metadata. The market sample contains a manual calculation and has no code block. There were no failed or skipped checks in the harness.

`uv run --locked --all-groups python scripts/validate_all.py` exited 0 with two warnings. The current manuscript has 67 uncited bibliography entries and the source registry has nine undated living pages with retrieval dates retained.

| Source basename | SHA-256 |
|---|---|
| `sample-market-economics.qmd` | `2fc500757bbf788dbf0854b01aa3695de82d5afd1239c66a34ff9d4c5e23ce1a` |
| `sample-statistical-forecasting.qmd` | `31ffa065c5950773c341053663096f107b9d7efe2bc90ca783a507715b54c299` |
| `sample-bess.qmd` | `8f40a371757ee46695f4bffcc44fff719ee37ece765e51558078b837c7492a54` |
| `sample-industrial-flexibility.qmd` | `62416837f93588bd9386d416c7b5998e83c2df90bf2d90a86a9714e48fc96862` |

**Disposition.** No blocker or major defect found within the assigned scope. The two forecasting refinements above are editorial suggestions for any later authorized revision. The calibration sources and project approval records were left unchanged.
