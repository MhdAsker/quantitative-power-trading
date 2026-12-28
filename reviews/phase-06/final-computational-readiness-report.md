# Phase 06 computational readiness

Prepared for author review on 2026-12-10. The starting repository had a curriculum candidate, a provisional research library, an editorial publication setup, and 25 passing tests. It had no installable laboratory or dependency lock. Curriculum `1.0.0-rc.1` still awaits author approval. The laboratory, data catalog and calibrations are provisional. The canonical curriculum retains 13 parts, 50 chapters and 201 lessons. The progress register has no active lesson. [Progress register](../../PROGRESS.yaml) · [Continuity ledger](../../CONTINUITY.md) · [Phase 05 readiness](../phase-05/final-editorial-readiness-report.md)

## Environment and architecture

The Windows verification ran Python 3.12.3 and uv 0.10.11. The lock resolved 118 packages across its declared targets, and the all-group Windows installation checked 110 packages. Versions exercised include tzdata 2026.6, NumPy 2.5.5, SciPy 1.18.1, PyArrow 25.0.1, Matplotlib 3.11.2, pytest 9.2.0, Jupyter 1.1.1, NBClient 0.11.0 and ipykernel 7.4.0. Both HTML builds used Quarto 1.11.9. Only Windows with Python 3.12 was executed here. The Linux GitHub workflow is configured for Python 3.12 and remains unrun on the hosted runner. [Environment](../../ENVIRONMENT.md) · [Lock](../../uv.lock) · [CI workflow](../../.github/workflows/validate.yml)

An installable `qpt_lab` package contains energy data intake, physical quantities, point-in-time selection and baselines, probabilistic diagnostics, an audited LP wrapper, bounded asset models and one plotting reference. The companion adds one clean-kernel notebook and a registry that executes the three authoritative editorial listings. Protocols, expected artifacts and completed run receipts are separate. The code and data remain outside the Quarto manuscript. [Architecture](../../COMPUTATIONAL_ARCHITECTURE.md) · [Experiment policy](../../EXPERIMENT_POLICY.md) · [Testing policy](../../COMPUTATIONAL_TESTING_POLICY.md)

Nine new skills and four revised skills cover the computational workflow. Energy data ingestion and validation have dedicated skills. The point-in-time skill covers leakage audit. The evaluation skill covers point and probabilistic forecasts, and the asset skill covers battery and industrial models. Reproducibility covers experiment review. Existing pedagogical code, numerical verification, illustration and snippet review cover teaching code, scientific figures, code review and listing execution.

## Data availability and rights

The [dataset register](../../research/dataset-register.yaml) has 20 positions. Seventeen provider records were checked at the documentation level. Three are repository-authored synthetic fixtures. **No historical provider payload was retrieved or staged.** The catalog includes SMARD, ENTSO-E, EPEX SPOT, German TSOs, JAO flow-based publications, DWD, ECMWF Open Data, ERA5, EEX gas and emissions, ICE coal, the UCI steel benchmark and NASA cell-ageing records. The review records source URLs, access paths, authentication, units, product clocks, revisions, coverage, provenance and limits. [Independent data review](data-engineering-review.md)

Rights are unresolved for 13 catalog records and restricted for five. Two records describe conditional permission for a named product and its applicable terms. Public display, a historical extract, exact-data redistribution and derived publications are separate rights questions. Credentials or commercial subscriptions, archived first receipt, applicable versions and series-specific terms remain blockers for specific empirical applications. The UCI benchmark and NASA laboratory lead cannot establish production performance or commercial battery revenue at a German site. [Data policy](../../DATA_POLICY.md) · [Licensing policy](../../DATA_LICENSING_POLICY.md)

The [energy schema](../../DATA_SCHEMA.yaml) separates native delivery bounds and elapsed duration from observation, issue, publication, receipt, retrieval and decision clocks. It preserves product and rule versions, normalized units and explicit quality and revision fields. Local tests covered injected raw retrieval, byte preservation, duplicates, gaps, CSV and typed Parquet, and Berlin's 23/25 hourly and 92/100 quarter-hour DST counts. The fixtures are the seven-row price CSV, the versioned central case inputs and a small set of probabilistic diagnostics. [Synthetic manifests](../../data/manifests/phase06-synthetic.yaml) · [Data entry point](../../data/README.md)

## Calibrations run

| ID | Verified synthetic result |
|---|---|
| A · Incremental generation cost | Fuel 60, carbon 25 and maintenance 4 yield **89 EUR/MWh** of electrical output. |
| B · Weekly baseline | Forecasts 54, 55 and 59 EUR/MWh. MAE **5.0 EUR/MWh**, RMSE **6.1373 EUR/MWh**, bias **+0.3333 EUR/MWh** on three matched targets. Two deliberate unavailable requests were rejected. |
| C · Linear optimization | HiGHS returned 1 and 0.5 MWh at an independently reconstructed **80 EUR**. Reported primal and objective discrepancies were zero. A 2.5 MWh requirement exceeded the two 1 MWh bounds and returned infeasible status without an accepted decision. |
| D · Battery energy balance | For a 1 MW, 2 MWh battery, stored energy moves **0.50 → 1.45 → 0.50 MWh**, allowing for floating-point rounding. It purchases 1 MWh and delivers 0.9025 MWh. Gross energy cash is **32.20 EUR** under the stipulated execution prices. |
| E · Industrial scheduling | The illustrative schedule preserves 1 MWh of process service, stays within windows and limits, and changes energy-only cost from **112 to 82 EUR**. Peak import rises from 0.80 to 1.30 MW. |

The forecast checks use a fixed UTC origin, exact lag keys, separate deadline, observed-label maturity and a declared scoring release. The availability check rejects a correction received after forecast issuance even when it arrives before the decision deadline. Tests also cover withheld and incomplete observations, reanalysis, rolling, expanding and sliding windows, and a frozen test fit. The separate probability fixture demonstrates coverage, width, crossing and dependence without treating marginal quantiles as joint paths. [Forecast protocol](../../FORECAST_PROTOCOL.md) · [Forecast review](forecasting-validity-review.md)

## Verification and independent review

| Check | Result |
|---|---|
| Environment and repository | Locked install and lock check passed. Repository validation passed with the two inherited warnings for 68 uncited manuscript entries and nine undated living sources. |
| Scientific and editorial regression | **77 passed, 24 subtests passed.** The final run reported zero failures and zero skips. Live provider integration was outside the executed suite. |
| Execution and publication | Three registered snippets matched stdout. One companion notebook executed in a fresh kernel. Main and calibration HTML both built, with the three calibration cells executed during preview rendering. |
| Reproduction and figure | The fixture generator recreated the seven rows byte for byte. Two full runs produced identical SHA-256 hashes for the numeric result, PNG and SVG. Both receipts verified 20 input hashes and three artifact hashes. The 1639 × 964 PNG was visually inspected and the SVG parsed. |
| Skills | All 45 Codex skill manifests passed the local validator. |
| Independent review | Eight independent reports cover data, forecasting, mathematical correctness, solver results, battery and industrial models, reproducibility, and software and pedagogy. Findings and rechecks are recorded in the [consolidated review](consolidated-findings.md). |

Final local outputs are in `experiments/results/phase06-final-20261210/`. The repeat uses `phase06-repeat-20261210`. The output directories contain `manifest.json`, `results.json` and both figure formats. These generated outputs are ignored by Git. The repository has an unborn branch, so the receipts identify the working snapshot using content hashes with no commit.

## Files and remaining decisions

| Scope | Created or updated |
|---|---|
| Project and environment | `pyproject.toml`, `uv.lock`, `ENVIRONMENT.md`, `.env.example`, `.gitignore`, `.gitattributes` and the CI workflow. |
| Canonical policies | Computational architecture and testing, data schema and policy, forecast protocol, experiment policy, code policy, case settings, constitution, charter, continuity, progress, validation and README. |
| Data and companion | Expanded source register with synthetic IDs, data guide and versioned manifests, two synthetic fixture files, `qpt_lab` source modules, a notebook, and snippet and figure registers. |
| Validation and provenance | Experiment schema and protocols, three new laboratory/data commands, integration with the existing validation stack, scientific regression tests and the scoped review records. |

Before any empirical use, decide which exact series and assets to acquire, confirm redistribution or derivative rights, and verify historical receipt times and delivery rules. The author still decides on curriculum approval, licensing for repository-authored fixtures, and formal advancement. Large model training, vendor adapters, dependence-aware inference, portfolio replay, reserve stacking, stochastic dispatch, and process optimization remain deferred to individually authorized lessons or research work. Starting in Phase 08, each production prompt covers one explicitly authorized lesson and stops after submission for author approval.

**Recommendation 2. Computational infrastructure provisionally ready, with documented limitations.** The five calibrations, locked environment and scientific checks are reproducible for the tested synthetic setting. Provider access and rights remain open. No lesson is authorized and Phase 07 has not begun.
