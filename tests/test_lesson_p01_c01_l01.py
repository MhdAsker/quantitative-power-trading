"""Reproduce the exact published cell for the first lesson."""

from pathlib import Path
import subprocess
import sys

from qpt_lab.quantities import aggregate_energy_mwh, power_to_energy


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from manuscript_source import parts


def test_manuscript_listing_matches_unit_aware_companion():
    lesson = ROOT / "manuscript/chapters/p01-c01-l01-power-energy-and-units.qmd"
    _, _, cells = parts(lesson.read_text(encoding="utf-8"))
    listing, = [cell for cell in cells if cell.options.get("label") == "lst-p01-c01-l01-interval-energy"]
    result = subprocess.run(
        [sys.executable, "-c", listing.code],
        capture_output=True,
        encoding="utf-8",
        check=True,
        timeout=15,
    )
    powers_mw = [4.0, 2.0]
    hours = [0.25, 0.25]
    energies_mwh = [power_to_energy(power, duration) for power, duration in zip(powers_mw, hours, strict=True)]
    total_mwh = aggregate_energy_mwh(powers_mw, hours)
    assert energies_mwh == [1.0, 0.5]
    assert total_mwh == 1.5
    assert result.stdout.splitlines() == [f"By interval: {energies_mwh} MWh", f"Combined: {total_mwh:.2f} MWh"]
