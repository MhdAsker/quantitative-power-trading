# Independent reproducibility review

Reviewer `p06_assets` · 2026-12-07. The review covers the experiment runner, deterministic price fixture and provenance handling authored by `root`. The reviewer implemented the unit and asset calculations. Their independent mathematical disposition is recorded separately.

## Reproduction checks

- Read the seven fixture records and reconstructed the eligible January 2026 UTC inputs. At 12:00 UTC on 11 January, the previous weekly slots yield 54, 55 and 59 EUR/MWh. The 500 EUR/MWh replacement first becomes available at 12:25 UTC. It falls after forecast issuance even though it falls before the 12:30 decision deadline.
- The three synthetic errors are 8, −7 and 0 EUR/MWh. Manual checks give mean absolute error 5, bias 1/3 and RMSE `sqrt(113/3)` EUR/MWh. Direct execution of `qpt_lab.calibrations.evaluate` reproduced those values and rejected the two deliberate invalid requests.
- Ran `uv run --locked --no-dev --group optimization python -m unittest discover -s tests -p test_lab_assets.py -q`. All 20 unit, solver and asset tests ran and passed. This is a replay of the implementing tests and does not establish their independence.
- Checked the configuration and experiment manifests for the five calibration IDs, synthetic labels, model assumptions and empty lesson links. The forecast has a fixed scoring window and no fitted model or hyperparameter search. The run provenance records local source hashes, dependency versions and the Git state. The repository has an unborn branch, so the current Git commit is absent.

## Initial findings

| ID | Severity | Reproduction and required disposition |
|---|---|---|
| P06-REPRO-01 | Major | A controlled clone of a source prior row and its corresponding target into a foreign data series expanded scored targets from three to four. Selecting target rows by delivery start alone can also admit target revisions. Pin the declared series, exact evaluation grid and score vintage. |
| P06-REPRO-02 | Major | A configuration origin with no UTC offset silently became 11:00 UTC rather than retaining the original 12:00 wall-clock hour on the review host. Use the canonical explicit-offset parser and reject offset-free fixture configuration. |
| P06-REPRO-03 | Major | An injected plotting failure left a `results.json` in the final run directory without a manifest. Retrying the same ID raised `FileExistsError`. Ensure failed or incomplete results are recognizable and cannot be mistaken for an executed experiment. Preserve completed run IDs. |
| P06-REPRO-04 | Minor | Hashes were recorded after the computation. A file changed during the computation could make the manifest name content different from what was executed. Check the declared synthetic fixture digest and compare input hashes across execution. |

These are synthetic laboratory results. The review did not use a historical download, validate a venue timetable, or reproduce a market, trading or asset outcome.

## Independent recheck after revision

- **P06-REPRO-01 closed.** Repeated the foreign-series injection and added a later revision for the first target. The runner scored exactly the declared three original observations, 62, 48 and 59 EUR/MWh.
- **P06-REPRO-02 closed.** The same offset-free timestamp now raises the canonical explicit-offset error. No local timezone default entered the fixture.
- **P06-REPRO-03 closed for computation and plotting failures.** The same injected plotting error left no final output or staging directory. Retrying the ID produced both result and manifest. Finalization reserves the run directory exclusively and writes the manifest last. Consumers must require the manifest and verify the output hashes to accept a run.
- **P06-REPRO-04 closed.** In an isolated copy, changing one fixture byte before execution failed the declared digest check. Changing the fixture inside a simulated calculation failed the post-execution input check. Neither probe published a run.
- Executed `uv run --locked --no-sync python -m qpt_lab.calibrations --run-id p06-independent-asset-audit --figures` in the installed environment. It produced all five calibration results, PNG and SVG output, and a run manifest. Independently recalculated and matched all 19 input hashes and the three artifact hashes. The manifest recorded a dirty working tree, an absent Git commit and the installed dependency versions. The runner finding status applies to this verified provisional snapshot.
