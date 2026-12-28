"""Run five bounded computational calibrations against declared synthetic inputs."""

import argparse
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import subprocess
from tempfile import TemporaryDirectory

from .assets import calibration_battery, calibration_industrial
from .energy_data import parse_utc, read_csv
from .fixtures import PRICE_DATASET_ID, PRICE_SOURCE_ID
from .forecasting import FeatureRequest, UnavailableFeature, point_scores, seasonal_persistence, select_feature
from .optimization import calibration_optimization
from .quantities import marginal_generation_cost_eur_per_mwh


def project_root() -> Path:
    """Find the repository from a notebook directory or the command line."""
    for candidate in (Path.cwd(), *Path.cwd().parents):
        if (candidate / "CASE_STUDY_CONFIG.yaml").is_file() and (candidate / "uv.lock").is_file():
            return candidate
    raise FileNotFoundError("Start within the textbook repository.")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def hash_file(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, payload) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(payload, stream, indent=2, ensure_ascii=False, sort_keys=True, allow_nan=False)
        stream.write("\n")


def calibration_forecast(root: Path, config: dict) -> dict:
    settings = config["price_forecasting"]
    origin = parse_utc(settings["forecast_origin_utc"])
    deadline = parse_utc(settings["decision_deadline_utc"])
    target_start = parse_utc(settings["target_start_utc"])
    lag = timedelta(hours=settings["lag_hours"])
    duration = timedelta(hours=1)
    requests = []
    for offset in range(len(settings["observed_price_eur_per_mwh"])):
        start = target_start + offset * duration
        requests.append(FeatureRequest(
            dataset_id=PRICE_DATASET_ID, source_id=PRICE_SOURCE_ID,
            bidding_zone=settings["bidding_zone"], market=settings["market"],
            product=settings["product"], market_rule_version=settings["market_rule_version"],
            delivery_start_utc=start, delivery_end_utc=start + duration,
            variable="price", unit="EUR/MWh",
        ))
    rows = read_csv(root / "data/synthetic/phase06-price-fixture.csv")
    target_release = {
        FeatureRequest.from_record(row): row.value
        for row in rows if row.revision_id == "r0" and row.quality_flag == "valid"
    }
    if any(request not in target_release for request in requests):
        raise ValueError("the declared original scoring release is incomplete")
    predicted = seasonal_persistence(rows, requests, origin, lag=lag, deadline=deadline)
    observed = [target_release[request] for request in requests]
    invalid_requests = (
        ([row for row in rows if row.revision_id == "r1"], requests[1].shifted(-lag)),
        (rows, requests[0]),
    )
    for candidates, request in invalid_requests:
        try:
            select_feature(candidates, request, origin, deadline)
        except UnavailableFeature:
            continue
        raise ValueError("the information filter admitted a deliberately unavailable record")
    return {
        "forecast_origin_utc": origin.isoformat(),
        "decision_deadline_utc": deadline.isoformat(),
        "delivery_start_utc": [request.delivery_start_utc.isoformat() for request in requests],
        "forecast_price_eur_per_mwh": list(predicted),
        "observed_price_eur_per_mwh": observed,
        "metrics_eur_per_mwh": point_scores(observed, predicted),
        "invalid_requests_rejected": len(invalid_requests),
    }


def evaluate(root: Path) -> dict:
    config = read_json(root / "CASE_STUDY_CONFIG.yaml")
    calculations = {
        "CAL-06-A": {"marginal_cost_eur_per_mwh": marginal_generation_cost_eur_per_mwh(**config["economics"])},
        "CAL-06-B": calibration_forecast(root, config),
        "CAL-06-C": calibration_optimization(),
        "CAL-06-D": calibration_battery(config),
        "CAL-06-E": calibration_industrial(config),
    }
    return {"data_basis": "synthetic", "case_version": config["version"], "calibrations": calculations}


def git_revision(root: Path) -> tuple[str | None, bool | None]:
    try:
        command = ["git", "-C", str(root)]
        status = subprocess.run(
            [*command, "status", "--porcelain"], capture_output=True, text=True, timeout=5
        )
        commit = subprocess.run(
            [*command, "rev-parse", "--verify", "HEAD"], capture_output=True, text=True, timeout=5
        )
    except (OSError, subprocess.SubprocessError):
        return None, None
    return (
        commit.stdout.strip() if commit.returncode == 0 else None,
        bool(status.stdout.strip()) if status.returncode == 0 else None,
    )


def fixture_hashes(root: Path) -> dict[str, str]:
    records = read_json(root / "data/manifests/phase06-synthetic.yaml")["datasets"]
    hashes = {}
    for record in records:
        path = (root / record["path"]).resolve()
        if not path.is_relative_to(root) or hash_file(path) != record["sha256"]:
            raise ValueError(f"{record['id']} does not match the declared synthetic input")
        hashes[record["path"]] = record["sha256"]
    return hashes


def run(root: Path, run_id: str, *, figures: bool = False) -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", run_id):
        raise ValueError("use a lowercase alphanumeric run ID with optional hyphens")
    if re.fullmatch(r"(?:con|prn|aux|nul|com[0-9]|lpt[0-9])", run_id):
        raise ValueError("use a portable run ID")
    root = root.resolve()
    output = root / "experiments" / "results" / run_id
    expected_hashes = fixture_hashes(root)
    if output.exists():
        raise FileExistsError(output)
    inputs = [
        root / name for name in (
            "CASE_STUDY_CONFIG.yaml", "DATA_SCHEMA.yaml", "uv.lock",
            "data/manifests/phase06-synthetic.yaml",
            "experiments/manifests/calibration.yaml", "companion/figure-register.yaml", "styles/textbook.mplstyle",
            "styles/semantic-colors.yaml",
        )
    ]
    inputs.extend(root / path for path in expected_hashes if path != "CASE_STUDY_CONFIG.yaml")
    inputs.extend(sorted((root / "companion/src/qpt_lab").glob("*.py")))
    dependency_names = ["numpy", "scipy", "tzdata"] + (["matplotlib"] if figures else [])
    packages = {name: version(name) for name in dependency_names}
    commit, dirty = git_revision(root)
    input_hashes = {path.relative_to(root).as_posix(): hash_file(path) for path in inputs}
    if any(input_hashes[path] != digest for path, digest in expected_hashes.items()):
        raise ValueError("an input changed while preparing the run")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="staged-", dir=output.parent) as directory:
        staged = Path(directory)
        results = evaluate(root)
        write_json(staged / "results.json", results)
        expected_artifacts = {"results.json"}
        if figures:
            from .figures import forecast_figure

            registered = read_json(root / "companion/figure-register.yaml")["figures"]
            expected_artifacts.update(
                f"{entry['artifact_stem']}.{suffix}" for entry in registered for suffix in entry["formats"]
            )
            forecast_figure(root, results["calibrations"]["CAL-06-B"], staged)
        if any(hash_file(path) != input_hashes[path.relative_to(root).as_posix()] for path in inputs):
            raise ValueError("an input changed while executing the run")
        artifacts = sorted(staged.iterdir())
        if {path.name for path in artifacts} != expected_artifacts or any(
            not path.is_file() or path.stat().st_size == 0 for path in artifacts
        ):
            raise ValueError("the run did not produce all declared, nonempty artifacts")
        artifact_hashes = {path.name: hash_file(path) for path in artifacts}
        write_json(staged / "manifest.json", {
            "run_id": run_id,
            "status": "executed_synthetic",
            "execution_time_utc": datetime.now(UTC).isoformat(),
            "command": f"python -m qpt_lab.calibrations --run-id {run_id}" + (" --figures" if figures else ""),
            "python": platform.python_version(),
            "platform": platform.platform(),
            "dependencies": packages,
            "git_commit": commit,
            "git_worktree_dirty": dirty,
            "inputs_sha256": input_hashes,
            "artifacts_sha256": artifact_hashes,
        })
        output.mkdir(exist_ok=False)
        for name in (*artifact_hashes, "manifest.json"):
            (staged / name).rename(output / name)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--figures", action="store_true")
    args = parser.parse_args()
    print(run(project_root(), args.run_id, figures=args.figures))


if __name__ == "__main__":
    main()
