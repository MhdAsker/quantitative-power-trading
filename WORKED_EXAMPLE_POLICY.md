# Worked example policy

Give each substantial quantitative concept a worked example when a small calculation can clarify the mechanism. Record its objective, input values, units, time and sign basis, constraints, intermediate steps, result, interpretation and limitations. Start with values a reader can track without running the code. Give the relevant units at each step and keep enough precision to verify the result independently.

Use the smallest case that can distinguish the important mechanisms. A power conversion can use one interval, a forecast comparison should name the issue and target times, and a battery or production schedule must include the intervals and boundaries that affect feasibility. For a market example, state what the participant can change, which quantities the example prices and what settlement or fees it leaves outside the model.

## Data basis and reproducibility

- **Illustrative.** Label constructed inputs in the prose and at each standalone table or figure. State their teaching purpose. Explain how simulated values were generated if a generator matters to the reasoning.
- **Empirical.** State provider, dataset, selection, observation period, vintage, units, rights and transformation steps. Keep the forecast and market information boundaries explicit. Record how the reader can reproduce or inspect the result.
- **Sourced example.** Cite the original version and exact locator. Explain adaptations and verify reused numbers. Mark any amount recomputed from published inputs.

Independent review reproduces consequential arithmetic with a separate calculation or equivalent program, checks signs and units, and matches prose, table and code results. Use exact arithmetic or a documented numerical tolerance. Test an informative boundary and show how rounding affects the reading when material. Keep full precision inside calculations and round only when presenting results.

Use a worked-example callout if it helps the reader locate the calculation. An extended derivation can remain in the main narrative. [Worked example template](templates/worked-example-template.md) · [Code policy](CODE_POLICY.md) · [Data licensing policy](DATA_LICENSING_POLICY.md)
