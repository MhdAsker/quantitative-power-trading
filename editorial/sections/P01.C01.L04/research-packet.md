---
lesson_id: P01.C01.L04
curriculum_version: 1.0.0-rc.1
research_status: submitted_for_review
researcher_id: p09_sources
verified_on: 2026-12-18
review_disposition: research-review.md
---

# Evidence packet · Delivery profiles and flexibility

The [lesson plan](plan.yaml) compares the energy and peak of two original profiles on the same measurement boundary. It uses German reporting to identify the interval quantity, European operator engineering to motivate the link between timed profiles and network assessment, and an illustrative industrial process to examine feasible shifting. The official passages below were inspected on 2026-12-18.

| Claim group | Source and locator | Finding and boundary |
|---|---|---|
| PROF-01 · German interval energy field | Bundesnetzagentur, SMARD, “Energy and power,” heading “The difference between megawatt hours and megawatts,” paragraphs starting “The chart shows Germany's actual” and “So the y-axis in the chart above”. Existing `bnetza_smard_energy_power`. [Publisher passage](https://www.smard.de/page/en/wiki-article/6080/203918/energy-and-power) | The specific generation and consumption plots report energy accumulated for each quarter hour in MWh. Dividing by 0.25 h yields an average power for that interval. The result is a unit conversion and reports no instantaneous extremum. This usage is a data example, with no inference about auction products, meter tariffs or all German datasets. |
| PROF-02 · Engineering use of profiles | National Grid Electricity Distribution, *Network Development Plan: Introduction & Methodology Report*, May 2026, printed p. 16 / PDF p. 17, “Customer Behaviour: DFES Behaviour Assumptions” and “Assessment Periods”; printed p. 17 / PDF p. 18, paragraph below Table 6. Existing `nged_ndp_methodology_2026`. [Official PDF, start of the passage](https://dso.nationalgrid.co.uk/downloads/15146/ndp-2026-introduction-methodology.pdf#page=17) | The operator models time-varying demand and generation, including assumptions about customers changing their time of consumption. It assesses representative conditions and compares expected seasonal peak loading with seasonal asset ratings. These are engineering examples from one British distribution operator. They support why timing and load shape matter, with no transfer of specific planning criteria or tariffs to Germany and no evidence that the lesson's 4 MW schedule satisfies any real network rating. |
| PROF-03 · Meaning and limits of flexibility | Bundesnetzagentur, “Flexibilität im Stromversorgungssystem,” page status 5 October 2026, §“Begriffsdefinition”. Proposed `bnetza_flexibility_2026` if used. [German regulator's definition](https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/VerteilerNetz/Flexibilitaet/start.html) | The regulator describes changing injection or withdrawal in response to an external signal to provide a system service and identifies magnitude, duration, rate of change, response time and location as characteristics. The toy process can illustrate how an eligible change relieves a stated interval-average cap. Its fixed total energy and equivalent process output are modeling assumptions specific to the example. Broader flexibility also includes changes that need not preserve energy. |
| PROF-04 · Interpretation of a flat profile | European Energy Exchange, “Terms & Definitions,” §“Base load”. Proposed `eex_glossary` if an explicit exchange terminology claim appears. [Exchange glossary](https://www.eex.com/en/glossary) | In this glossary, base load refers to a flat power delivery shape throughout the delivery period. A lesson may use “flat” or “base-shaped” for the one-hour arithmetic case. A physical demand peak is the maximum of the chosen observations over their stated averaging duration. It does not specify exchange product hours, physical fulfilment or a current rule. |
| PROF-05 · Signed changes, energy and interval peak | Original instructional calculation at a demand-positive connection. Let $P_t$ be interval-average power in MW and $\Delta t_t$ the elapsed hours over disjoint intervals $[d_t,d_{t+1})$. The demonstrated duration is 0.25 h in all four intervals. | Each profile integrates to 4 MWh. Peaked sequence 2, 6, 2, 6 MW yields interval amounts 0.5, 1.5, 0.5, 1.5 MWh and peak 6 MW. Flat sequence 4, 4, 4, 4 MW has 1 MWh in each interval and peak 4 MW. Each adjacent low–high pair moves 0.5 MWh from the high interval to the low interval through paired signed changes of +2 and −2 MW. A 5 MW limit defined on these quarter-hour averages rejects the peaked profile and allows the flat one. A peak formed from interval averages does not resolve a shorter-duration peak. |
| PROF-06 · Asset illustration and case-study provenance | Repository [case study settings v0.2.0](../../../CASE_STUDY_CONFIG.yaml) and [case study map](../../../CASE_STUDY_MAP.md#track-c--battery-energy-storage-systems). Original lesson scenario for the industrial 4 × 0.25 h comparison. | The reference battery has a 1 MW rated power and shared inverter limit, and 2 MWh stored-energy capacity. It cannot deliver a 2 MW quarter-hour reduction at the connection, irrespective of available energy. At 1 MW throughout a quarter it can deliver at most 0.25 MWh there, subject to availability and remaining usable energy. An energy comparison alone cannot establish feasibility, actual losses or a repeatable schedule. The repository's separate reference industrial scenario has two one-hour intervals, a 1 MWh divisible job and a 1 MW process cap. The four-quarter-hour worked illustration is distinct and should explicitly state its own equivalent service, allowable intervals and the power cap of its shiftable process. |

## Evidence use

These public sources establish units, examples of engineering practice and terminology. They contain no dataset or reproduced graphic used by the lesson. The exact toy schedule, its boundary and all numerical conditions are introduced by the lesson. The four intervals are specified by elapsed duration to keep clock conventions and market calendar rules out of the calculation. The mathematical formulation follows the approved interval notation. Any operational claim exceeding the scope above should be narrowed or separately verified.

Use the existing SMARD and National Grid bibliography keys. Optional official source metadata, if cited, are below.

```bibtex
@misc{bnetza_flexibility_2026,
  author       = {{Bundesnetzagentur}},
  title        = {Flexibilität im Stromversorgungssystem},
  year         = {2026},
  date         = {2026-10-05},
  url          = {https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/VerteilerNetz/Flexibilitaet/start.html},
  urldate      = {2026-12-18}
}

@misc{eex_glossary,
  author       = {{European Energy Exchange}},
  title        = {Terms and Definitions},
  url          = {https://www.eex.com/en/glossary},
  urldate      = {2026-12-18}
}
```

Independent review should verify publication identity, passages and arithmetic before drafting. No material evidence gap impedes the planned account.
