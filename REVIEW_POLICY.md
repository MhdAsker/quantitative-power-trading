# Curriculum and lesson review

The managing editor assigns scope-specific reviews from the [canonical curriculum](CURRICULUM.yaml), the approved plan, and the actual lesson. Select the union of the always-required roles, mapped curriculum reviews, and applicable lesson tags in [review routing](REVIEW_ROUTING.yaml). Check applications, claims, figures, derivations and executable code for additional routes when the draft arrives. Record each selection and its reason. Review scope follows what the reader will see.

| Responsibility | Focus and expected evidence |
|---|---|
| Domain reviewer | Checks the physical, economic, mathematical, or operational mechanism for the current subject and confirms relevant assumptions. |
| Pedagogy and continuity reviewer | Checks prerequisites, named concept ownership, cognitive load, objective-to-assessment alignment, case milestones and deferred content. |
| Electricity market domain reviewer | Rechecks governing source, effective delivery dates, venue/product scope, historical granularity, settlement and participation. |
| Mathematical reviewer | Checks definitions, derivations, dimensions, signs and limiting cases. |
| Statistical and machine learning reviewer | Checks information times, splits, baselines, leakage, metrics, dependence, calibration and transfer. |
| Optimization reviewer | Rebuilds the objective and feasible region, checks status and tolerances, and validates recourse, fallback and sensitivity. |
| BESS domain reviewer | Checks grid and cell conventions, operating feasibility, degradation and the award, activation, availability and settlement trail. |
| Industrial flexibility reviewer | Checks process assumptions, scheduling constraints, procurement basis, measurement and counterfactuals. |
| Trading and economic reviewer | Reconciles the operational information boundary, exposure, execution, physical delivery, costs, and modeled or actual settlement. |
| Computational reviewer | Executes the authoritative snippet and companion test, independently checks numerical results, and records the actual command, versions and outputs. |
| Citation auditor | Checks claim-to-source fidelity, locators, original versus secondary evidence, accessibility and bibliographic metadata. |
| Manuscript editor | Reviews the explanation and voice after substantive findings are addressed. Sends material changes back to the relevant review. |
| Publication reviewer | Inspects the actual author preview, including its scope, layout, heading hierarchy, citations, references, equations, tables, figures, and code. |

One qualified reviewer can cover compatible routes with separate scoped receipts. For example, a foundational power lesson may combine domain and dimensional analysis. A balancing participation lesson routes to market authority and citation checks. Gradient boosting requires forecasting, mathematics, code and pedagogy. Stochastic dispatch also invokes optimization, BESS and economic checks. Industrial scheduling requires process feasibility and an independently reconciled cost calculation.

Use an independent subagent or a separate human reviewer where available. Supply the actual artifact, its fingerprint, scoped curriculum and prerequisites, and primary evidence. Reviewers independently reproduce consequential calculations and record findings before the writer changes the manuscript. Record reviewer identity, version, scope, verdict and disagreements. The managing editor consolidates duplicate findings and requests independent rechecks. Initial reviewers leave the manuscript to the writer.

If independent subagents are unavailable, a fresh sequential pass can organize findings. Disclose reduced independence and identify actual reviewers. A different human or agent from the writer must evaluate the final revision. An independent research reviewer must also differ from the packet researcher. When a reviewer cannot inspect a source or run a computation, record the unverified scope and its consequence.

Curriculum review assesses coverage and sequencing. Lesson review assesses the actual content, derivations, evidence and examples. Use the [individual report](templates/lesson-review.md) and [consolidated ledger](templates/lesson-findings.yaml). Publication and manuscript authorization are author decisions.

## Semantic quality gates

| Area | Evidence required where applicable |
|---|---|
| Learning and theory | Explain the addressed problem, relevant mechanism, assumptions and conditions before presenting a method. Demonstrate the derivation depth defined in the lesson plan and verify the outcome and limitations independently. [Derivation policy](DERIVATION_POLICY.md) · [Teaching methodology](TEACHING_METHODOLOGY.md) |
| Code | Present the mathematics and input first, then a short focused example with actual verified output and interpretation. Use the tested companion where appropriate. A conceptual lesson can document why code adds little. [Code policy](CODE_POLICY.md) |
| Research and citations | Verify the exact source edition, accessible passage, bibliography key, claim support, rights, period, limitations and whether the claim is theory, rule, empirical, computed, illustrative or interpretive. [Evidence policy](EVIDENCE_POLICY.md) · [Citation policy](CITATION_POLICY.md) |
| Market validity | Verify jurisdiction, venue, product, effective date and historical resolution from official sources. Separate schedules, physical flows, positions, reserve capacity, activation and settlement. [Market rules](MARKET_RULES.md) |
| Forecasting and modeling | Verify target, delivery, origin, deadline, vintages, publication and receipt, temporal splits, preprocessing and matched benchmarks. Check that lagging and revisions cannot expose future values. Bound performance claims by the evaluated information and market regime. [Forecast protocol](FORECAST_PROTOCOL.md) |
| Optimization and risk | Rebuild objective and constraints, check feasibility, solver status, residuals, numerical tolerances, risk interpretation and which decisions are non-anticipative. [Experiment policy](EXPERIMENT_POLICY.md) |
| BESS | Reconcile duration, rated and usable capacity, state, efficiency, power, operating modes, losses, availability and initial and terminal assumptions. Confirm any commitments, awards, activation, degradation and settlement basis. Public prices support inputs, while asset-level revenue needs execution and settlement evidence. [Computational architecture](COMPUTATIONAL_ARCHITECTURE.md) |
| Industrial flexibility | Verify fixed and flexible load, required service, energy, windows, deadline, power, peak and procurement terms. Treat rebound or quality constraints where relevant. Report energy-only savings within the modeled boundary and distinguish them from production economics and commercial evidence. [Case studies](CASE_STUDY_MAP.md) |
| Trading and economic application | Identify the information set, decision, constraint, exposure, trade, obligation and cash flow separately. Check pricing, signed quantities, costs, liquidity, slippage, degradation and balancing exposure when relevant. Compare executable scenarios rather than attributing a forecast score to profit. [Experiment policy](EXPERIMENT_POLICY.md) |
| Voice and publication | Verify original explanatory prose, introduced symbols, natural research integration and an inspected author preview. Confirm that citations, equations and code display and that cross-references point to the intended concepts. [Authorial voice](AUTHORIAL_VOICE.md) · [Publication guide](PUBLICATION_GUIDE.md) |

Automated checks establish specific properties such as identifiers, file syntax, links, input checks, calculation fixtures and rendering. Scientific and editorial review evaluates what those checks cannot establish, including sound reasoning, sufficiency of evidence, educational treatment, application boundaries and narrative coherence. The strength of a review comes from its documented checks.

## Finding severity and recheck

| Severity | Meaning |
|---|---|
| `blocker` | Academically, scientifically or operationally unacceptable. Examples include an incorrect equation or governing rule, fabricated evidence, material leakage, infeasible dispatch, an unsupported revenue claim or a prerequisite violation. |
| `major` | Material to learning or scientific interpretation. Examples include insufficient theory or derivation, a weak example, unclear assumptions or a code demonstration that misses the stated concept. |
| `minor` | Local wording, notation or presentation issue with limited consequence. |
| `suggestion` | Optional improvement with no consequence for gate passage. |

Each finding names a role, affected lesson, precise location, issue, evidence or reproduction, severity, recommended correction and reviewer. Preserve dissent and document the managing editor's reasoned disposition. Use `open`, `resolved` or `deferred` in the findings ledger. For both `blocker` and `major`, require a substantive independent recheck before assigning `resolved` and submitting for author review. Document accepted deferrals and their rationale on minor findings or suggestions. Historical `blocking` and `editorial` labels remain readable as the severity recorded at the time. Adopt the four current labels in new records.

## Manuscript quality rubric

For each applicable dimension score from zero to its maximum. Full marks require the corresponding evidence in the manuscript or editorial record. Partial marks must identify a located defect and justify the deduction. Use `not applicable` only with a rationale tied to the lesson plan. For example, an institutional explanation that needs no Python can omit the code dimension. Report both the raw points and the normalized score `100 × points earned / applicable points`. The proposed threshold is 90 out of 100 where a score supports the editorial decision.

| Dimension | Maximum | Full credit requires |
|---|---:|---|
| Theoretical depth | 15 | Mechanism, assumptions and conditions support independent understanding. |
| Mathematical correctness and rigor | 20 | Correct equations, defined quantities, compatible units and a justified derivation depth. |
| Pedagogical clarity | 15 | A reader can move from the problem to the conclusion with the declared prior knowledge. |
| Worked numerical examples | 10 | Verified inputs, intermediate reasoning, result, interpretation and limitations. |
| Code quality and educational relevance | 10 | Focused reproducible code teaches the stated mathematical or operational idea. |
| Electricity market and trading relevance | 10 | The interpretation names a decision, information boundary and consequence supported by the model or rules. |
| Research integrity | 10 | Evidence supports the claim at its stated scope and exercises use permitted data. |
| Continuity and prerequisites | 5 | Introductions, stable references and case assumptions agree with the canonical curriculum. |
| Prose and publication quality | 5 | Sustained readable prose, clear hierarchy, usable expressions, figures and tables. |

Blocking defects require correction and re-review regardless of score. These include incorrect equations, undefined essential symbols, wrong units, consequential arithmetic errors, invalid market facts, fabricated citations or results, unsupported commercial claims, data leakage, infeasible battery operation, invalid production assumptions, unverified output presented as tested, material prerequisite violations, and unauthorized curriculum or approved manuscript changes. Use [the manuscript review template](templates/manuscript-review-template.md) to record evidence, scores, decisions and follow-up checks.

## Editorial calibration

Calibration samples are independently reviewed production fixtures. Assign reviewers who did not write the sample. Record formats rendered, tool versions, inspected passages, independently computed values, defects, severity, revisions and rechecks. When independence is reduced, describe the extent explicitly. The calibration verdict supports author review of the standards and layout. The formal lesson workflow still applies to every item entering the published manuscript.
