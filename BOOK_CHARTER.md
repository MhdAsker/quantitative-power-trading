# Book charter

## Identity and purpose

**Title:** *Quantitative Power Trading: Forecasting, Machine Learning and Optimization in European Electricity Markets*

The book will explain how physical constraints, institutional rules, data-generating processes, forecasts, decisions, and risk controls combine in European power trading. Germany is the principal worked market, always situated within European coupling, cross-border flows, balancing platforms, and EU regulation.

The intended contribution is an integrated technical treatment: physical and market foundations are not decorative preliminaries, forecasting is evaluated against decisions, optimization includes uncertainty and operational constraints, and trading systems are treated as controlled production systems.

## Audience

Primary readers are advanced undergraduate or graduate students, quantitative analysts, data scientists, energy economists, engineers entering market roles, and practitioners seeking a rigorous cross-disciplinary reference. Readers are expected to know calculus, linear algebra, probability, and basic programming; concise refreshers are included where power-market use differs from generic treatments.

## Learning outcomes

After completing the book, a reader should be able to:

- explain how European power-system physics constrains market design and trading;
- distinguish products, venues, time scales, roles, and settlement mechanisms in Germany and coupled Europe;
- build auditable, time-zone-safe market datasets without leakage;
- select and evaluate statistical, machine-learning, and probabilistic forecasting methods;
- formulate deterministic, stochastic, and robust power-trading optimization models;
- design backtests that include information availability, execution, imbalance, fees, and risk;
- translate research into monitored, governed production trading systems;
- identify where a conclusion depends on a dated market rule or empirical assumption.

## Scope

Included: generation, load, grids and balancing; EU/German institutions; spot, intraday, balancing, forward, emissions, and flexibility products; data engineering; statistical and machine-learning forecasts; probabilistic forecasts and scenarios; mathematical optimization; bidding and portfolio strategies; risk and backtesting; production architecture, controls, and governance.

Excluded unless needed to support the above: retail tariff design, detailed power-plant engineering, generic machine-learning tutorials, exhaustive legal commentary, investment valuation of entire utilities, personal trading anecdotes, and claims based on proprietary results that cannot be audited.

The book is educational and technical, not investment advice. Examples must not imply guaranteed profitability.

## Pedagogical architecture

The curriculum begins with the physical system, economics and market mechanisms. It moves through trustworthy data, mathematics and statistics, time series, machine learning, probability and decision theory. Financial loss and tail risk precede risk-aware optimization. Asset trading and industrial scheduling apply those methods before production and the capstones. The canonical order and lesson prerequisites are in [CURRICULUM.yaml](CURRICULUM.yaml).

Every section has stable learning objectives, prerequisites, key terms, notation, evidence needs, and an exit check. Worked examples should recur across chapters where continuity improves understanding, but no example may smuggle in an unintroduced concept.

In the editorial workflow, a section means one curriculum lesson. Phase 03 proposes the first curriculum release candidate. The author must approve the curriculum before an editor authorizes a lesson. Specialist review assignments follow [REVIEW_POLICY.md](REVIEW_POLICY.md).

## Editorial workflow

### Roles

- **Managing editor:** records one lesson authorization and each approval from explicit author decisions, appoints roles, and resolves conflicts.
- **Section author:** plans, researches, and drafts; cannot independently approve their section.
- **Research reviewer:** checks evidence sufficiency and source fidelity.
- **Market reviewer:** checks institutional accuracy and temporal validity when market claims occur.
- **Quantitative reviewer:** checks mathematics, code, data logic, models, and numerical claims when applicable.
- **Continuity reviewer:** checks prerequisites, terminology, notation, and cross-references.
- **Citation auditor:** checks claim-to-source coverage and bibliography integrity.
- **Final editor:** edits only after substantive findings are resolved.

One person or agent may fill several reviewer roles if qualified, but the final independent reviewer must have a different identifier from the section author.

### Serial state machine

1. **Planned:** a template-based plan exists; no prose is authorized.
2. **Authorized:** the managing editor records the author's explicit decision and names that lesson as `active_section`.
3. **Researching:** a research packet is assembled with source-level claim mapping.
4. **Research review:** evidence coverage and source authority are accepted or returned.
5. **Ready to draft:** objectives, boundaries, notation, and evidence are frozen for the first draft.
6. **Drafting:** only this section's manuscript file may receive substantive prose.
7. **In review:** independent reviews are recorded; authoring pauses except for trivial corrections requested by the editor.
8. **Revising:** findings are addressed with a response log.
9. **Ready for approval:** all gates pass and validation/render are green.
10. **Approved:** the editor records the author's approval of the reviewed fingerprint and clears `active_section`. A later author prompt can authorize the next section.

No next section enters `authorized` while the current one remains in flight. Preparatory curriculum maintenance does not count as section writing, but it must not pre-author prose.

Beginning in Phase 08, each manuscript production prompt covers one explicitly authorized lesson. Read its approved curriculum specification, preceding approved lessons and continuity handoff. Verify research, approve the plan and evidence through the existing gates, and develop the original explanation, formulation, derivation, worked examples and necessary tested companion code. Submit the one lesson for independent domain, mathematical, computational and editorial review. Resolve findings, render and inspect the lesson, then present it for author approval and stop. The author approves each lesson separately. Progression into another lesson and batch writing each require separate explicit authorization.

Run this workflow through the [lesson-production skill](.agents/skills/lesson-production/SKILL.md) and its [operating guide](LESSON_PRODUCTION.md).

### Approval gates

| Gate | Required evidence |
|---|---|
| Plan | Approved section plan; prerequisite and scope check |
| Research | Claim-source matrix; source copies/links; limitations; freshness dates |
| Draft | Objectives met; no out-of-scope chapter content; examples reproducible |
| Market | Dated rules verified against authoritative sources, or marked not applicable |
| Quantitative | Derivations, units, code, leakage, evaluation, and assumptions checked, or not applicable |
| Continuity | Terms, notation, dependencies, and cross-references reconciled |
| Citations | All citation keys resolve; material claims supported; no citation laundering |
| Independent review | Reviewer distinct from author; findings resolved |
| Technical | `validate_all.py` and Quarto HTML render pass |
| Editorial | Final edit preserves technical meaning; editor records approval |

## Evidence standard

Claims are classified as: mathematical, definitional, institutional, empirical, interpretive, or illustrative. The class determines sourcing and review. Research literature supports generalizable methods and findings; official documents support rules; code and data support computed results. A secondary source that cites a primary source is not a substitute when the primary source is accessible.

## Versioning and change control

- Stable section IDs never change after prose is approved. Retitles do not change IDs.
- Curriculum changes that alter prerequisites or scope require an entry in `CONTINUITY.md`.
- After author approval, submit a change request with educational need, prerequisite and continuity effects, and affected stable IDs. Record author approval and increment the curriculum version before reissuing the views. Defer new topics in the curriculum change register.
- Market facts carry `effective_on`, `verified_on`, and `next_review` dates in `MARKET_RULES.md`.
- Approved prose changes require reopening the section in `PROGRESS.yaml`, a reason, and proportionate re-review.
- Bibliography keys are stable and human-readable; merging duplicate records must preserve cited keys or update all citations atomically.

## Phase 0 acceptance criteria

Phase 0 is complete when the repository contains the requested governance documents, complete ordered curriculum, dependency map, machine-readable progress ledger, centralized bibliography, reusable workflow skills, templates, automated validators, and a renderable Quarto skeleton; the checks pass; no substantive chapter has been written; and unresolved design decisions are explicitly presented for human approval.

