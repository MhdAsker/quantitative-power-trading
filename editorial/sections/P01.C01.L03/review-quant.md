# Independent lesson review · P01.C01.L03

Reviewer `p09_science` · writer `codex-editor` · 2026-12-18

Reviewed manuscript SHA-256 `e56c6b95cfa30788fe40f115b554767f21a8da50552515f1dff8af3af52257d9`, figure SHA-256 `4b15feb4cd1ff044045c859c013553ea1b80e6e4a78b07df481f17db3405a852`, and the three exercise solutions.

| Route | Verdict | Independent check |
|---|---|---|
| `domain` | Pass | The ENTSO-E FAQ supports the Continental Europe scope and synchronous-area definition. Sections 3.7–3.7.1 of its 2013 engineering document support the initial response sign and the role of synchronously rotating machines. The lesson keeps the ENTSO-E convention separate from its own explicitly signed surplus-minus-requirement equation. The constant-exchange example folds network loss into effective requirement and excludes short-term stored rotor energy from driving supply. |
| `mathematics_statistics` | Pass | Computing from the stated areas gives 108 − 100 = +8 MW, 88 − 100 = −12 MW, and 100 − 106 = −6 MW. Using exact rational arithmetic gives +2/5 and −2/5 MWh for the lesson and +3/10 and −3/10 MWh for exercise 2. I parsed the SVG and independently checked horizontal scales of 92 pixels per minute and vertical scales of 7 pixels per MW in both rectangles. |
| `pedagogy_continuity` | Pass | L02 supplies the spatial boundary, L01 supplies time conversion, and this lesson uses both to separate physical balancing from interval accounting. The exercises assess both objectives. The synchronized-area exercise correctly directs the learner to the participant's measured quantities, assigned position, period and boundary. |
| `editorial` | Pass | The reasoning connects the disturbance, direction of frequency response, signed imbalance and cancellation in order. The main example gives enough information to calculate a power difference and the second gives enough information to calculate energy. Two local distinctions would improve precision. |

| ID | Route | Severity | Finding and recommended revision |
|---|---|---|---|
| L03-Q-01 | `domain` | Minor | The corrective-action paragraph introduces a wider synchronous area just after the toy sets outside exchange to zero. Identify remote response as an application to an actual interconnected system and keep the toy closure inside its boundary. In exercise solution 1, use “driving supply increase” consistently with the model's definition, since instantaneous measured injection may include the inertial response. |
| L03-Q-02 | `pedagogy_continuity` | Minor | Identify the five-minute numbers as prescribed comparison residuals in an illustrative interval account. This makes it easier to follow the switch from the earlier instantaneous driving mismatch and reinforces the limits of the inferred frequency and settlement results. |

No material finding. Confirm the local wording against the final source and exercises. The physical sign and synchronism checks rely on the public technical passages. [ENTSO-E 2019 FAQ](https://www.entsoe.eu/news/2019/05/28/entso-e-technical-report-on-the-january-2019-significant-frequency-deviations-in-continental-europe/) · [ENTSO-E 2013 engineering explanation](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/resources/OS_NC/130227-AS-NC_OS_Supporting_Document_final_.pdf#page=16)

## Independent recheck · 2026-12-18

Reviewer `p09_science`. Revised manuscript SHA-256 `ec679858d94488f3edbd4b8d99838ffde05e782e99bbf4a26f0ad380740ba182`. The figure still matches SHA-256 `4b15feb4cd1ff044045c859c013553ea1b80e6e4a78b07df481f17db3405a852`.

| Route | Verdict | Recheck |
|---|---|---|
| `domain` | Pass | L03-Q-01 is resolved. The local toy closes its imbalance inside the area with its zero net exchange assumption. The interconnected example identifies a wider scope for response. Solution 1 specifies a driving supply increase of 6 MW. |
| `mathematics_statistics` | Pass | Replayed signed calculations with exact durations. The revised wording preserves the −6 MW perturbation in exercise 1 and the cancellation of +0.40 and −0.40 MWh in the five-minute account. |
| `pedagogy_continuity` | Pass | L03-Q-02 is resolved. The illustration now names the measured-minus-scheduled comparison in MW, declares rotating-machine behavior outside scope, and derives its signed energy in MWh. |
| `editorial` | Pass | The revised paragraphs retain the sequence of physical explanation, closed-area calculation and operational interpretation. |

### Final layout recheck

Reviewer `p09_science` verified manuscript SHA-256 `2da5d440f8c8323321f3774a8eeaa6cadc19e8aaa345d10a4504624da27da5a0`. The table retains both driving supply values, the signed mismatches and initial directions. The preceding paragraph explicitly fixes the 100 MW requirement in both cases. The following paragraph retains both subtractions and the boundary of the corrective-action example. Domain, mathematics and statistics, pedagogy and continuity, and editorial routes pass. L03-Q-01 and L03-Q-02 remain resolved.
