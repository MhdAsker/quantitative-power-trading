# Laboratory environment

`pyproject.toml` declares the package and dependency groups. `uv.lock` pins the resolved distributions. Use Python 3.12 for the reference run. The dependency contract allows Python 3.11–3.13. Phase 06 executed the laboratory on Windows with Python 3.12.3 and uv 0.10.11. CI targets Python 3.12 on Linux. [uv project synchronization](https://docs.astral.sh/uv/concepts/projects/sync/)

```console
uv sync --locked --all-groups --python 3.12
uv run --locked --all-groups python scripts/validate_all.py
uv run --locked --all-groups python -m pytest -q
uv run --locked --all-groups python scripts/validate_lab.py --execute
```

| Group | Use |
|---|---|
| Core | Standard-library Python and tzdata. Required for Berlin DST on hosts without an IANA database. Set `PYTHONTZPATH` to an empty string in a controlled environment when using the locked tzdata instead of the host database. [Python zoneinfo](https://docs.python.org/3/library/zoneinfo.html#data-sources) |
| Data | PyArrow for typed Parquet and round-trip tests. CSV and the offline transport contract use the standard library. [PyArrow Parquet](https://arrow.apache.org/docs/python/parquet.html) |
| Optimization | SciPy and its resolved NumPy dependency for the small CPU HiGHS calibration. [SciPy HiGHS](https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html) |
| Development | pytest for the locked CI tests. Existing unittest cases run through pytest. |
| Publication | Matplotlib and Jupyter for PNG, SVG, notebooks and Quarto calibration. Quarto and a PDF engine are external tools. [Publication guide](PUBLICATION_GUIDE.md) · [NBClient execution](https://nbclient.readthedocs.io/en/latest/client.html) |

The Phase 06 forecasting and probability references use the standard library. Add optional statistical, ML or deep-learning groups when an authorized experiment uses those packages. Basic examples need only a CPU. Install the optimization group to run the five calibrations. Add publication for the representative plot and data for Parquet. To update dependencies, resolve the lock deliberately, review its diff and rerun the calibrations. Package download requires normal dependency installation access. The laboratory uses only local fixtures at execution time.

Use the blank [.env.example](.env.example) only for locally authorized provider access. The example code and routine CI use no provider credentials. Keep your local credential file ignored and pass only the necessary variable to the intended provider client. [Data policy](DATA_POLICY.md)
