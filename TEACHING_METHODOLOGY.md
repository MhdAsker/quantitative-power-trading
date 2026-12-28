# Teaching methodology

Each lesson earns its place through a decision, physical mechanism or research question a reader could encounter in European electricity markets. Open with that situation. Build the reader's intuition with a small, bounded case and state the prior lessons it assumes. Explain the mechanism, applicable conditions, limits and failure cases before drawing conclusions.

| Teaching move | Expected work |
|---|---|
| Motivation | Identify the physical, trading, operational or analytical decision and its consequence. |
| Intuition | Use an electricity-market example at a scale a reader can reason through. |
| Theory | State what the concept explains, how it works and where its assumptions fail. |
| Mathematics | Define variables and units, present dependencies in order, derive central results and interpret each term. |
| Worked case | Use labelled inputs and calculate the intermediate steps by hand where practical. |
| Code | Add a narrowly scoped Python demonstration when it clarifies the mechanism. |
| Research | Explain the question, method, finding, assumptions and limits of directly relevant evidence. |
| Interpretation and application | Translate the result into a change in flows, forecast quality, feasible actions, exposure or costs. Name the role, choice, available information and accounting basis. |
| Limitations and practice | Address plausible misconceptions. Use a mix of conceptual, mathematical, computational and decision exercises as warranted. |

These moves describe a reasoning sequence. Combine or omit headings to suit the argument. Institutional lessons may use a role diagram or dated timeline. Quantitative lessons should normally include a manual anchor before a fitted model or a solver call.

Prior knowledge is a graph edge. A motivating forward reference identifies its later lesson and preserves the reader's ability to finish the current one. Teach each core definition at its first home. Later lessons may use a short reminder before extending the concept.

The canonical lesson specifies learning objectives and competencies. A lesson plan refines the inputs, assessment, explanation sequence, word budget and evidence without expanding the approved scope. A successful exercise demonstrates the stated competence through an observable calculation, diagnosis, justification or decision.

## Integrating research in the lesson

Develop theory and the reader's worked reasoning before introducing the study that tests, extends or challenges it. Select a verified source for the specific contribution. Identify its market, period, product, information set, method, comparator and metric where those features govern interpretation. Report results within that frame and explain why they might change under a different market regime, decision window or set of constraints. An estimated improvement in a forecast metric needs distinct decision evidence before it supports a claim about trading value.

Keep established theory, published evidence, original interpretation, reproduced outputs and constructed examples identifiable in prose. An abstract or a metadata record has limited evidentiary scope. For a dated rule, cite the controlling authority and verify jurisdiction, effective interval and current applicability. Use the [research library guidance](research/README.md), [evidence policy](EVIDENCE_POLICY.md) and [market rule register](MARKET_RULES.md).

## Recurring applications

Teach applications in the order of the [case milestones](CASE_STUDY_MAP.md) and use the versioned assumptions in [case study configuration](CASE_STUDY_CONFIG.yaml).

- **Battery.** Move from device limits, energy balance and efficiency to economics, deterministic dispatch, admissible market participation, uncertainty and reliability. State grid-side power signs, usable capacity, initial and terminal energy, losses and degradation treatment. Test the interval schedule for physical feasibility. Market participation claims require dated eligibility and procurement terms. Commercial claims need the applicable award, availability, activation, delivery and settlement evidence.
- **Industrial flexibility.** Move from fixed and flexible demand through operating regimes, procurement, forecasting and feasible scheduling to uncertainty and joint optimization. Define the production service, meter boundary, fixed load, operating window, task deadline, power and peak limits and comparable baseline. State what is conserved and what may rebound. A feasible toy schedule supports the mechanism within its model. A claim about plant flexibility or savings requires process and contract evidence.

Use a case where its next step supports the objective. Surface changed parameters as explicit variants. Identify a relevant practitioner and the consequence of their action, such as a changed position, a binding equipment limit or a changed procurement bill. Use the [worked example](WORKED_EXAMPLE_POLICY.md) and [exercise](EXERCISE_POLICY.md) policies to tie the application to a reproducible check.
