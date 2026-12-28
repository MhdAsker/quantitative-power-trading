---
lesson_id: P01.C01.L03
curriculum_version: 1.0.0-rc.1
research_status: submitted_for_review
researcher_id: p09_sources
verified_on: 2026-12-18
review_disposition: research-review.md
---

# Evidence packet · Frequency and instantaneous balancing

The [lesson plan](plan.yaml) requires the direction of the initial frequency change following an active-power imbalance, the meaning of a synchronous area and the difference between interval energy accounting and continuous operation. The worked case uses illustrative powers and durations for arithmetic. No dynamic frequency trajectory, reserve specification, settlement period length or charge is needed.

## Search and evidence

The search used the official German regulator's SMARD article, ENTSO-E's archived engineering support and technical-report announcement, and Swissgrid's grid data explanation. The relevant passages and publication identities were inspected on 2026-12-18.

| Claim group | Source and locator | Finding and boundary |
|---|---|---|
| FREQ-01 · German grid operation and qualitative direction | Bundesnetzagentur, SMARD, “Electricity Market Explained – Generation and Consumption,” 2 June 2021. Paragraph after the link to the companion consumption article, beginning with the relationship between balanced generation and consumption and a stable frequency. Existing key `bnetza_smard_generation_consumption`. [Publisher passage](https://www.smard.de/en/electricity-market-explained-generation-and-consumption-204522) | The article states Germany's 50 Hz nominal operating point, describes upward and downward tendencies associated with excess and shortage and identifies balancing as an operational response. Use for the sign of a disturbance from an initially balanced state. Frequency level by itself does not identify the current mismatch or its source, since imbalance and response can change after the event. |
| FREQ-02 · Synchronous area and Continental setpoint | ENTSO-E, “ENTSO-E technical report on the January 2019 significant frequency deviations in Continental Europe,” 28 May 2019. Headings “What is a synchronous area?”, “Why is frequency so important in a power system?” and “When does electricity security of supply get affected?”. Proposed key `entsoe_deterministic_frequency_2019`. [ENTSO-E technical-report announcement](https://www.entsoe.eu/news/2019/05/28/entso-e-technical-report-on-the-january-2019-significant-frequency-deviations-in-continental-europe/) | In ordinary interconnected operation the electrically joined networks of a synchronous area operate at a synchronised frequency. The Continental Europe setpoint is 50 Hz. The source also discusses short imbalances around changes in scheduled activity. Do not copy country counts, thresholds or historical excursion measurements. Avoid assuming that nominally 50 Hz systems are necessarily synchronous, or that each point has an identical local measurement during a disturbance. |
| FREQ-03 · Immediate physical response | European Network of Transmission System Operators for Electricity, *Supporting Document for the Network Code on Operational Security*, 27 February 2013, §§3.7 and 3.7.1, p. 16, including the Continental Europe nominal-frequency footnote. Proposed key `entsoe_operational_security_supporting_2013`. [Official engineering document](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/resources/OS_NC/130227-AS-NC_OS_Supporting_Document_final_.pdf#page=16) | An imbalance between active-power supply and demand is accompanied by a frequency response from synchronously rotating machines. In a coherent area initially near a balanced state, a shortage draws down the kinetic energy of coupled rotating machines as their speed falls. A surplus raises that stored energy and the frequency initially tends upward. The size of an excursion requires more system information than the mismatch sign alone. Use the qualitative engineering explanation from this historical supporting document. Exclude its equation, parameter choices, historical trend statements and draft rule provisions. |
| FREQ-04 · Independent Swiss operational illustration, optional | Swissgrid, “Current grid key figures,” undated living page. Sections “Frequency” and “Use of control energy in Switzerland.” Proposed key `swissgrid_current_grid_key_figures` if used. [Swiss transmission operator page](https://www.swissgrid.ch/en/home/operation/grid-data/current-data.html) | The source identifies the Continental Europe setpoint at 50 Hz and gives illustrative categories of corrective actions in the Swiss balancing context. Additional feeding-in or load reduction can offset a shortfall. Reduced feeding-in or additional load can offset a surplus. Use only these qualitative operating observations. Do not infer cross-border rules, quantities, dispatch timing, device response or legal obligations. The chart data are unnecessary. |
| FREQ-05 · Signed power and time aggregation | Original teaching calculation. Compare injections of 108 and 88 MW against 100 MW of effective requirement, with losses included once and net interchange fixed or zero. | The residuals are +8 and −12 MW. In a separate prescribed illustration, +8 MW for 3 minutes gives +0.4 MWh, and −12 MW for 2 minutes gives −0.4 MWh, with a zero residual sum. The example establishes cancellation in a signed accounting total. It does not simulate real balancing, equate system-wide power mismatch with a party's commercial imbalance or establish return to 50 Hz. |

## Settlement scope

The lesson can distinguish the continuous physical state from the sum of signed energy over a stated accounting interval through FREQ-05. Describe actual settlement only generically as reconciliation of commercial volumes over an applicable interval, without assigning a party position, balancing adjustment, period length, price or obligation to the toy case. If the planned text needs a claim about the legally defined EU imbalance, verify the scope and applicable version of the Electricity Balancing Guideline against its formal register before introducing that claim. The current example does not need it.

## Access and source identity

The sources above are public and inspected at the listed locators. Use original paraphrase and uncopied computational illustration. No third-party graph, chart values, units extracted from an operational dataset, or proprietary balance information is required. The SMARD article and Swissgrid's living dashboard are dated here by inspection in addition to the available publication metadata. ENTSO-E's 2013 explanatory report is dated and archived. Its historical date does not support a current regulatory claim.

Bibliography proposals for the technical sources if used. Verify existing keys before adding.

```bibtex
@misc{entsoe_deterministic_frequency_2019,
  author       = {{European Network of Transmission System Operators for Electricity}},
  title        = {{ENTSO-E} Technical Report on the January 2019 Significant Frequency Deviations in Continental Europe},
  year         = {2019},
  date         = {2019-05-28},
  url          = {https://www.entsoe.eu/news/2019/05/28/entso-e-technical-report-on-the-january-2019-significant-frequency-deviations-in-continental-europe/},
  urldate      = {2026-12-18}
}

@techreport{entsoe_operational_security_supporting_2013,
  author       = {{European Network of Transmission System Operators for Electricity}},
  title        = {Supporting Document for the Network Code on Operational Security},
  institution  = {ENTSO-E},
  year         = {2013},
  date         = {2013-02-27},
  url          = {https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/resources/OS_NC/130227-AS-NC_OS_Supporting_Document_final_.pdf},
  urldate      = {2026-12-18}
}

@misc{swissgrid_current_grid_key_figures,
  author       = {{Swissgrid}},
  title        = {Current Grid Key Figures},
  url          = {https://www.swissgrid.ch/en/home/operation/grid-data/current-data.html},
  urldate      = {2026-12-18}
}
```

Independent review should verify the locators and scope. No material evidence gap impedes drafting the planned account.
