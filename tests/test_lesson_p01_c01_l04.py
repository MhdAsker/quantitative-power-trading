"""Verify the exact delivery-profile listing against the unit-aware companion."""

from pathlib import Path
import subprocess
import sys

from qpt_lab.quantities import aggregate_energy_mwh


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from manuscript_source import parts


def test_equal_hourly_energy_profile_listing():
    lesson = ROOT / "manuscript/chapters/p01-c01-l04-delivery-profiles-and-flexibility.qmd"
    _, _, cells = parts(lesson.read_text(encoding="utf-8"))
    listing, = [cell for cell in cells if cell.options.get("label") == "lst-p01-c01-l04-profiles"]
    execution = subprocess.run(
        [sys.executable, "-c", listing.code],
        capture_output=True,
        encoding="utf-8",
        check=True,
        timeout=15,
    )
    profiles = ([2, 6, 2, 6], [4, 4, 4, 4])
    energy = [aggregate_energy_mwh(profile, [0.25] * 4) for profile in profiles]
    peaks = [float(max(profile)) for profile in profiles]
    assert energy == [4.0, 4.0]
    assert peaks == [6.0, 4.0]
    assert execution.stdout.splitlines() == [f"Energy (MWh): {energy}", f"Peak (MW): {peaks}"]
