# Derivation policy

Choose the depth from the lesson's objective, curricular requirements and available prerequisites. Record the choice and its justification in the plan. A recurring concept should receive its first complete derivation at its assigned teaching home. Later lessons can reuse the result with a short reminder and a stable reference. [Mathematical standards](MATHEMATICAL_STANDARDS.md) · [Dependency map](PEDAGOGICAL_DEPENDENCIES.md)

| Depth | Reviewer expects | Typical case |
|---|---|---|
| 1 · Direct formulation | Physical or economic motivation, definitions and units, the relationship, a calculation and its interpretation. | Power–energy conversion, residual load, simple stored-energy update. |
| 2 · Educational derivation | Explicit assumptions, decisive intermediate steps, a manual example and an informative boundary case. | Deriving an OLS normal equation, interpreting quantile loss or solving an efficiency-adjusted arbitrage break-even price. |
| 3 · Advanced treatment | Declared spaces and information stage, assumptions, rigorous formulation, a proof or proof outline of the central result, limiting cases and a grounded application. | Convex duality, CVaR on discrete scenarios, non-anticipativity or joint asset scheduling. |

## Exposition

State the question and objective. Define variables and parameters, time indices, units and constraints. Give the governing relationship and explain what each term represents. Expose the step at which the central assumption is used. Work through a numerical or schematic check, connect to Python where it makes the reasoning easier to reproduce, and finish with interpretation and limitations.

Identify definitions, identities, models, estimators and empirical claims. A proof outline must give the theorem's usable assumptions and the key reasoning, with a verified foundational source for arguments deferred beyond the lesson. Distinguish sufficient from necessary conditions, strict from weak inequalities, and local from global conclusions. Explain any normalization, exchange of limits, conditional expectation, feasibility assumption or convexity condition used in the argument where it changes the result.

## Review

The reviewer checks variable domains, dimensions, signs and index alignment by tracing the derivation independently. Select a boundary case that can expose the relevant error, such as a zero quantity, an exhausted battery, a quantile atom, or a discontinuity in a constraint. For optimization, also check solver status and tolerances and reconstruct a candidate's feasibility and objective independently. Use the [derivation template](templates/mathematical-derivation-template.md).
