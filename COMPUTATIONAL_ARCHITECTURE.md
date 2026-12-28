# Computational architecture

The laboratory begins with an electricity-system or decision question. Explain the mechanism, write the formulation, and compute the smallest meaningful case by hand before presenting Python. Use the companion to test the assumptions and extend the result. Interpret both the quantities and the decision they can support. [Teaching methodology](TEACHING_METHODOLOGY.md) · [Code policy](CODE_POLICY.md)

## Repository layout

| Location | Ownership |
|---|---|
| `companion/src/qpt_lab/` | Reusable Python reference implementations for energy data, physical quantities, point-in-time selection, forecasting, uncertainty, assets, optimization and representative plotting. |
| `companion/notebooks/` | Clean-kernel extensions that retain an explicit learning objective, prerequisites, source data, mathematical setup, interpretation and limitations. Add notebooks when an authorized lesson needs them. |
| `companion/snippet-register.yaml` | Stable listing IDs and verified expected outputs. An existing calibration cell is itself the source. Future lesson cells should draw from one tested artifact when the publication workflow supports that. |
| `data/` and `research/dataset-register.yaml` | Canonical data contract and rights, provenance and small local fixtures. Raw and processed provider payloads are local and ignored. |
| `experiments/` | Versioned research protocols. Each execution writes a new local receipt and output directory, including data versions and hashes. |
| `companion/figure-register.yaml` and `styles/` | Figure provenance and accessible description. Reuse the Phase 05 color and plotting configuration. |
| `tests/` and `scripts/` | Deterministic reference calculations, controlled rejections and repository validation. |

Use the installable `qpt_lab` package for a function shared by a lesson, notebook or experiment. Develop additional modules only when a calculation is independently testable and used. Leave production clients, services, orchestration, execution adapters and large experiments outside this reference package.

## Case and decision contracts

| Track | Current infrastructure and next implementation boundary |
|---|---|
| A · German price forecasting | A complete UTC slot key, matched origin and target clock, eligible receipts, simple persistence and paired errors. Use the synthetic origin in [case settings](CASE_STUDY_CONFIG.yaml) for calibration. Add native product histories and statistical or ML models in their respective authorized lessons. |
| B · Interconnected markets | An explicit zone and period-specific native delivery key. Match delivery boundaries without silently converting underlying products. Physical flow, scheduled exchange and net position are separate series. Local, pooled and transfer evaluation require a declared target, dated rules and equivalent information sets. |
| C · Battery | Grid-side powers are nonnegative by direction and stored energy is propagated across intervals. Include explicit availability, operating mode, usable energy, terminal boundary and commitment treatment. Future reserve and multistage models add dated obligations, delivery and settlement evidence. |
| D · Industrial site | Compare a declared baseline and a feasible alternative at equivalent process service, energy and deadline. Check nonshiftable demand, eligible windows, power and import limits. Add ramping, minimum run, curtailment, rebound, storage or on-site generation only with explicit additional terms. |

The forecasting interface carries target, issue and delivery clocks, horizon and source vintage. The optimization input names feasible actions, probabilities for joint scenarios where needed, decision cutoffs, prices known or simulated at those cutoffs, and carry-in physical state. The optimizer returns status, decisions and residuals. Record the intended and executed actions separately, then reconcile their delivery and cash against simulated or actual ledger evidence.

A purchase increases a long commercial position and contributes negative cash at a positive price. Metered import and physical injection retain their own sign conventions. Apply exactly one interval-duration conversion before multiplying signed MWh by EUR/MWh. Fees, slippage, bid-ask spread, imbalance and degradation require separate terms. Distinguish forecast error, simulated decision value and realized cash. Compare forecasts with a matched baseline and decisions with a feasible benchmark. A perfect-information benchmark is an upper comparison only when both sides share constraints and objective. [Notation](NOTATION.md) · [Forecast protocol](FORECAST_PROTOCOL.md) · [Experiment policy](EXPERIMENT_POLICY.md)

All five Phase 06 calibrations are synthetic and outside the approved lesson sequence. Later work can extend the interfaces to dependence-aware forecast testing, probabilistic paths, robust optimization, non-anticipative asset bidding and production controls as the corresponding lessons are individually authorized.
