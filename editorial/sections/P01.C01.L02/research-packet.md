# Research packet · P01.C01.L02 · Generation, load and metering boundaries

Researcher `p09_l02_research`, 2026-12-11. Scope follows the [lesson plan](plan.yaml) and [approved prerequisite handoff](../P01.C01.L01/handoff.md). The lesson explains gross and net readings before reconciling one illustrative delivery. It uses no copied data, market-product terms, legal rules, or national loss percentages.

## Evidence and locators

| Claim | Source and locator | Finding and boundary |
|---|---|---|
| An installation can produce electricity and consume part of that electrical output in its operation. The SMARD generation series described here treats grid feed-in as net generation. Its electricity-use figures are defined at the grid boundary and omit onsite PV energy that never enters the public grid. | Bundesnetzagentur, SMARD, “Electricity Market Explained – Generation and Consumption,” 2 June 2021. Paragraphs immediately below the article photo beginning with the definition of generation and then the description of consumption. Proposed citation key `bnetza_smard_generation_consumption`. [Publisher passage](https://www.smard.de/en/electricity-market-explained-generation-and-consumption-204522) | The page was publicly accessible and the relevant paragraphs were inspected. Use for the definitions of those SMARD series. Do not equate the grid-wide load series with a sum of final-customer meters or extrapolate to every official series. The linked guide reproduces other data fields with imprecise English labels, so refrain from restating those fields. |
| Electrical resistance dissipates energy as heat in conductors. A broad network input–output accounting difference can contain physical losses, nontechnical losses and other factors. | National Grid Electricity Distribution, “What Causes Losses?” Opening definition and categories, then “Technical Losses” under “Variable Losses.” Proposed citation key `nged_what_causes_losses`. [Distribution operator's engineering explanation](https://commercial.nationalgrid.co.uk/smarter-networks/losses/what-causes-losses) | Public operator engineering guidance. The site gives no article publication date. Use the loss mechanism and the distinction between physical loss and reported accounting difference. Do not transfer British charging practices or quote the guide's formula. |
| An international annual statistical reporting definition deducts generating auxiliaries and losses in the main generator transformers from gross output. It treats transmission and distribution losses separately and distinguishes statistical differences from loss categories. | `annual_electricity_heat_questionnaire_2026` if used. Joint questionnaire instructions disseminated by Eurostat. August 2026 cover, Tables 1 and 2, passage beginning “Table 2” and heading “Net electricity production,” PDF page 7. Table 3, items 15–19, PDF page 10 for separate categories. [Official PDF](https://ec.europa.eu/eurostat/documents/d/energy/electricity_heat-questionnaire_instructions) | Optional statistical comparator. Public joint Eurostat/IEA/UN questionnaire, reference years 2025 onward. Source illustrates why a net-output field needs a dataset-specific meter convention. The illustrative station account assumes no additional station loss, so it remains 105 − 2 = 103 MWh. Avoid legal or effective-date conclusions beyond the source's reporting scope. |
| A German transmission operator distinguishes procurement to cover grid losses from its separate billing treatment. | `tennet_grid_losses_de` if used. TenneT TSO GmbH, “Grid losses,” opening paragraphs before the first calendar-year table. [Operator publication](https://netztransparenz.tennet.eu/electricity-market/transparency-pages/transparency-germany/network-figures/grid-losses/) | Optional German market connection. Use only the fact that the operator publishes its own loss procurement quantities and costs. Its historical table data and legal tariff treatment are outside the scoped worked calculation. Public living page, no publication date apparent. |
| 103 MWh enters a modeled branch, 100 MWh exits and 3 MWh dissipates within the declared network segment. Moving the first meter to the station generator gives 105 MWh with 2 MWh used by auxiliaries. | Original illustrative worked example. Independent calculation should verify the nested balances. | One common hour, stated measurement locations and orientation, no internal storage change or additional injection or withdrawal, negligible station transformer loss, and exact metering in the toy model. The real-world residual may involve omitted flows or mismatched records. |

No material evidence gap impedes drafting. The reviewer should distinguish a bookkeeping residual from a demonstrated physical loss. A bidirectional battery or factory PV example may be framed as a hypothetical pair of measurement points, without empirical performance claims. The scoped plan omits Python because the nested balances fit by hand.

## Proposed bibliography

Existing references identify SMARD and National Grid Electricity Distribution as corporate authors, but cover different documents. The keys below identify the verified passages above. Include optional entries only when the corresponding source enters the lesson.

```bibtex
@misc{bnetza_smard_generation_consumption,
  author       = {{Bundesnetzagentur}},
  title        = {Electricity Market Explained -- Generation and Consumption},
  howpublished = {SMARD},
  year         = {2021},
  month        = {June},
  url          = {https://www.smard.de/en/electricity-market-explained-generation-and-consumption-204522},
  urldate      = {2026-12-11}
}

@misc{nged_what_causes_losses,
  author       = {{National Grid Electricity Distribution}},
  title        = {What Causes Losses?},
  url          = {https://commercial.nationalgrid.co.uk/smarter-networks/losses/what-causes-losses},
  urldate      = {2026-12-11}
}

@misc{annual_electricity_heat_questionnaire_2026,
  author       = {{Eurostat} and {International Energy Agency} and {United Nations Statistics Division}},
  title        = {Electricity and Heat Annual Questionnaire From Reference Year 2025 Onwards and Historical Revisions},
  year         = {2026},
  month        = {August},
  url          = {https://ec.europa.eu/eurostat/documents/d/energy/electricity_heat-questionnaire_instructions},
  urldate      = {2026-12-11}
}

@misc{tennet_grid_losses_de,
  author       = {{TenneT TSO GmbH}},
  title        = {Grid Losses},
  url          = {https://netztransparenz.tennet.eu/electricity-market/transparency-pages/transparency-germany/network-figures/grid-losses/},
  urldate      = {2026-12-11}
}
```
