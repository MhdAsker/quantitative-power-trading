# Experiment policy

An experiment begins with a specific comparison and ends with an inspectable result. Record the question, applicable lesson IDs, exact dataset version and checksum, market-rule version, target definition and forecast information contract. Specify fit, validation and final test intervals with their clocks and label maturity. A deterministic hand-calculation calibration records which fields do not apply. Commit the protocol and preserve earlier findings. [Experiment schema](experiments/experiment-schema.yaml) · [Calibration protocols](experiments/manifests/calibration.yaml)

Use a baseline matched in inputs, coverage, horizon, objective and decision constraints. Freeze scoring and model selection before final holdout. Document calibration and search budgets, seeds, solver settings, numerical tolerances, condition checks and output metrics. Use a dependence-aware comparison such as paired loss differences with a declared serial-correlation treatment when a research design requires inference. Report economic and statistical outcomes on their own declared bases.

For a reproducible run, record the command, executing versions, source commit where available, dirty state, input hashes, receipts and produced artifacts. Review dataset and output rights independently. Regenerated synthetic results should agree for fixed inputs and an appropriate numerical tolerance. Hardware, fonts, platform and libraries can change binary outputs. Compare like environments when requiring exact bytes. [Data policy](DATA_POLICY.md) · [Data licensing](DATA_LICENSING_POLICY.md)

After the locked environment is installed, run the provisional calibrations from the repository root.

```console
uv run --locked --all-groups python -m qpt_lab.calibrations --run-id first-local --figures
```

Choose a new run ID for each retained run. The runner verifies the input checksums, computes and plots in a private staging directory, and writes the completion receipt after other artifacts. The synthetic CSV, diagnostics fixture and central case configuration have declared content hashes. As the working tree has no initial commit, a local receipt can have a null commit and a dirty tree. The recorded hashes identify the inspected inputs. A reserved directory without a completion receipt indicates interrupted publication of that output. Preserve or inspect such a directory separately and use a fresh output ID if necessary.

The result includes five synthetic calibrations and only one representative plot. Large historical replay, notebook execution against commercial data, live experiments and lesson implementations require their own authorized plan.
