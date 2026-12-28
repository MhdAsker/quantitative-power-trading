"""Regression probes for cross-integration and numerical review findings."""

from dataclasses import replace
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from qpt_lab.assets import calibration_battery
from qpt_lab.calibrations import calibration_forecast, read_json, run
from qpt_lab.energy_data import read_csv, write_csv
from qpt_lab.fixtures import price_fixture
from qpt_lab.optimization import solve_linear_program
from qpt_lab.quantities import procurement_cost_eur


ROOT = Path(__file__).resolve().parents[1]
CASE = "CASE_STUDY_CONFIG.yaml"
CSV = "data/synthetic/phase06-price-fixture.csv"


class LabCloseoutTests(unittest.TestCase):
    def test_scoring_grid_excludes_foreign_series(self):
        config = read_json(ROOT / CASE)
        rows = read_csv(ROOT / CSV)
        with TemporaryDirectory() as work:
            root = Path(work)
            path = root / CSV
            path.parent.mkdir(parents=True)
            write_csv([*rows, *(replace(row, bidding_zone="FR") for row in rows)], path)
            outcome = calibration_forecast(root, config)
        self.assertEqual(outcome["observed_price_eur_per_mwh"], [62, 48, 59])
        self.assertEqual(outcome["invalid_requests_rejected"], 2)

    def test_fixture_refuses_host_timezone_defaults(self):
        config = read_json(ROOT / CASE)["price_forecasting"]
        config["forecast_origin_utc"] = "2026-01-11T12:00:00"
        with self.assertRaises(ValueError):
            price_fixture(config)

    def test_missing_figure_never_publishes_a_run_receipt(self):
        files = (
            CASE, CSV, "DATA_SCHEMA.yaml", "uv.lock", "data/synthetic/probabilistic-fixture.json",
            "data/manifests/phase06-synthetic.yaml", "experiments/manifests/calibration.yaml",
            "companion/figure-register.yaml", "styles/textbook.mplstyle", "styles/semantic-colors.yaml",
        )
        with TemporaryDirectory() as work:
            root = Path(work)
            for name in files:
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, target)
            with patch("qpt_lab.figures.forecast_figure"):
                with self.assertRaisesRegex(ValueError, "declared, nonempty artifacts"):
                    run(root, "incomplete", figures=True)
            self.assertFalse((root / "experiments/results/incomplete").exists())

    def test_directional_override_cannot_exceed_rated_power(self):
        config = read_json(ROOT / CASE)
        config["battery"].update(charge_power_limit_mw=2, shared_inverter_limit_mw=None)
        with self.assertRaisesRegex(ValueError, "exceed rated power"):
            calibration_battery(config)

    @patch("scipy.optimize.linprog")
    def test_lp_objective_discrepancy_uses_declared_absolute_tolerance(self, solve):
        solve.return_value = SimpleNamespace(
            status=0, success=True, x=[1.0], fun=1e12 + 50, message="test fixture",
        )
        result = solve_linear_program([1e12], bounds=[(0.0, 1.0)])
        self.assertEqual(result.status, "invalid_solution")
        self.assertEqual(result.objective_discrepancy, 50)
        self.assertIsNone(result.decision_vector)

    def test_procurement_rejects_nonfinite_interval_cost(self):
        with self.assertRaisesRegex(ValueError, "interval cost"):
            procurement_cost_eur([1e308], [2])
