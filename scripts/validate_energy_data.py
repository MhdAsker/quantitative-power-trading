"""Validate local canonical CSV or Parquet intervals without contacting providers."""

import argparse
from pathlib import Path

from qpt_lab.energy_data import missing_intervals, parse_utc, read_csv, read_parquet


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument(
        "--grid", nargs=3, metavar=("START", "END", "MINUTES"),
        help="optional archive coverage check for one selected series per file",
    )
    args = parser.parse_args()
    errors = 0
    for path in args.paths:
        reader = {".csv": read_csv, ".parquet": read_parquet}.get(path.suffix.lower())
        try:
            if not reader:
                raise ValueError("use a canonical .csv or .parquet file")
            rows = reader(path)
            if args.grid:
                begin, end, minutes = args.grid
                gaps = missing_intervals(rows, parse_utc(begin), parse_utc(end), int(minutes))
                if gaps:
                    raise ValueError(f"{len(gaps)} missing or unusable intervals, first {gaps[0][0].isoformat()}")
            print(f"{path}: {len(rows)} canonical records")
        except (OSError, ImportError, ValueError) as exc:
            errors += 1
            print(f"{path}: {exc}")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
