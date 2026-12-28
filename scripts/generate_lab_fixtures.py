"""Reproduce the tracked synthetic price CSV or check its exact content."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from qpt_lab.calibrations import read_json
from qpt_lab.energy_data import write_csv
from qpt_lab.fixtures import price_fixture
from validation_common import ROOT


FIXTURE = ROOT / "data/synthetic/phase06-price-fixture.csv"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="create the checked-in fixture")
    args = parser.parse_args()
    settings = read_json(ROOT / "CASE_STUDY_CONFIG.yaml")["price_forecasting"]
    previous, actual, _ = price_fixture(settings)
    with TemporaryDirectory() as work:
        candidate = Path(work) / FIXTURE.name
        write_csv([*previous, *actual], candidate)
        if args.write:
            FIXTURE.write_bytes(candidate.read_bytes())
        elif not FIXTURE.is_file() or candidate.read_bytes() != FIXTURE.read_bytes():
            raise SystemExit("Synthetic fixture drift. Review the inputs before regenerating.")
    print(f"{FIXTURE.relative_to(ROOT)}: {len(previous) + len(actual)} deterministic rows")


if __name__ == "__main__":
    main()
