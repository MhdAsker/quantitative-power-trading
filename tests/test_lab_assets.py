"""Physical, economic and solver checks for the provisional asset laboratory."""

import importlib.util
import json
import sys
import unittest
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "companion" / "src"))

from qpt_lab.assets import (
    BatterySpec,
    IndustrialSpec,
    calibration_battery,
    calibration_industrial,
    evaluate_industrial_schedule,
    shift_divisible_process,
    simulate_battery,
)
from qpt_lab.optimization import calibration_optimization, solve_linear_program
from qpt_lab.quantities import (
    aggregate_energy_mwh,
    average_power_mw,
    capacity_factor,
    interval_duration_hours,
    marginal_generation_cost_eur_per_mwh,
    power_to_energy,
    procurement_cost_eur,
    time_weighted_price_eur_per_mwh,
    trade_cash_flow_eur,
    volume_weighted_price_eur_per_mwh,
)


def load_case():
    return json.loads((ROOT / "CASE_STUDY_CONFIG.yaml").read_text(encoding="utf-8"))


class PhysicalQuantitiesTests(unittest.TestCase):
    def test_unit_explicit_power_to_energy(self):
        self.assertEqual(power_to_energy(4, 0.25), 1)
        self.assertEqual(power_to_energy(4000, 0.25, power_unit="kW", energy_unit="kWh"), 1000)
        self.assertEqual(power_to_energy(4000, 0.25, power_unit="kW"), 1)
        self.assertEqual(power_to_energy(-4, 0.25), -1)
        with self.assertRaisesRegex(ValueError, "use MW"):
            power_to_energy(1, 0.25, power_unit="MWh")

    def test_elapsed_utc_hours_on_dst_boundaries(self):
        for start, end, hours in (
            ("2025-03-30T00:00:00+01:00", "2025-03-31T00:00:00+02:00", 23),
            ("2025-10-26T00:00:00+02:00", "2025-10-27T00:00:00+01:00", 25),
            ("2025-10-26T02:00:00+02:00", "2025-10-26T02:00:00+01:00", 1),
            ("2025-04-04T00:00:00Z", "2025-04-04T00:40:00Z", 2/3),
        ):
            with self.subTest(start=start):
                self.assertAlmostEqual(
                    interval_duration_hours(datetime.fromisoformat(start), datetime.fromisoformat(end)),
                    hours,
                )
        with self.assertRaisesRegex(ValueError, "offset-aware"):
            interval_duration_hours(datetime(2025, 1, 1), datetime(2025, 1, 2))
        with self.assertRaisesRegex(ValueError, "positive"):
            stamp = datetime.fromisoformat("2025-04-04T00:00:00Z")
            interval_duration_hours(stamp, stamp)

    def test_irregular_interval_power_aggregation(self):
        self.assertEqual(aggregate_energy_mwh([2, 4], [1, 0.25]), 3)
        self.assertAlmostEqual(average_power_mw([2, 4], [1, 0.25]), 2.4)
        with self.assertRaises(ValueError):
            aggregate_energy_mwh([2, 4], [1])
        with self.assertRaises(ValueError):
            average_power_mw([2, 4], [1, 0])

    def test_price_aggregation_has_two_different_bases(self):
        self.assertAlmostEqual(time_weighted_price_eur_per_mwh([-20, 40], [1, 0.25]), -8)
        self.assertAlmostEqual(volume_weighted_price_eur_per_mwh([-20, 40], [1, 2]), 20)
        with self.assertRaisesRegex(ValueError, "positive"):
            volume_weighted_price_eur_per_mwh([-20, 40], [0, 0])
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            volume_weighted_price_eur_per_mwh([-20, 40], [2, -1])

    def test_capacity_factor_zero_and_invalid_rating(self):
        self.assertEqual(capacity_factor(0, 4, 2), 0)
        self.assertEqual(capacity_factor(6, 4, 2), 0.75)
        for rating in (0, -4, float("nan")):
            with self.subTest(rating=rating), self.assertRaises(ValueError):
                capacity_factor(2, rating, 1)

    def test_procurement_and_trade_signs_at_negative_prices(self):
        self.assertEqual(procurement_cost_eur([-20, 60], [2, 0.5]), -10)
        self.assertEqual(trade_cash_flow_eur(-20, 2, 1), 39)
        self.assertEqual(trade_cash_flow_eur(-20, -2, 1), -41)
        self.assertEqual(trade_cash_flow_eur(60, -0.5, 1), 29)

    def test_generation_cost_uses_the_correct_bases(self):
        self.assertAlmostEqual(marginal_generation_cost_eur_per_mwh(36, 0.6, 0.2, 75, 4), 89)
        with self.assertRaisesRegex(ValueError, "fraction"):
            marginal_generation_cost_eur_per_mwh(36, 60, 0.2, 75, 4)
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            marginal_generation_cost_eur_per_mwh(36, 0.6, -0.2, 75, 4)


@unittest.skipUnless(importlib.util.find_spec("scipy"), "install the optimization dependency group")
class SolverTests(unittest.TestCase):
    def test_solver_calibration_objective_status_and_constraints(self):
        result = calibration_optimization()
        optimum = result["optimum"]
        self.assertEqual(optimum["status"], "optimal")
        self.assertEqual(optimum["solver_status"], 0)
        self.assertEqual(optimum["decision_vector"], (1, 0.5))
        self.assertEqual(optimum["objective_value"], 80)
        self.assertLessEqual(optimum["max_equality_residual"], optimum["tolerance"])
        self.assertEqual(result["infeasible_probe"]["status"], "infeasible")
        self.assertIsNone(result["infeasible_probe"]["decision_vector"])
        self.assertIsNone(result["infeasible_probe"]["objective_value"])

    def test_inequality_and_unbounded_status(self):
        optimum = solve_linear_program((-20.0,), inequality_matrix=((1.0,),), inequality_rhs=(0.5,))
        self.assertEqual(optimum.decision_vector, (0.5,))
        self.assertEqual(optimum.objective_value, -10.0)
        self.assertEqual(optimum.max_inequality_violation, 0.0)
        unbounded = solve_linear_program((-20.0,))
        self.assertEqual(unbounded.status, "unbounded")
        self.assertIsNone(unbounded.objective_value)

    def test_nonoptimal_solver_vector_is_not_exposed(self):
        solver = SimpleNamespace(status=1, success=False, message="time limit", x=[0.6], fun=12.0)
        with patch("scipy.optimize.linprog", return_value=solver):
            result = solve_linear_program((20.0,))
        self.assertEqual(result.status, "limit")
        self.assertIsNone(result.decision_vector)

    def test_postsolve_validation_rejects_bad_vector_and_bad_objective(self):
        for vector, objective in (([1.1], 22.0), ([0.5], 5.0)):
            solver = SimpleNamespace(status=0, success=True, message="reported optimum", x=vector, fun=objective)
            with self.subTest(vector=vector), patch("scipy.optimize.linprog", return_value=solver):
                result = solve_linear_program((20.0,), bounds=((0.0, 1.0),))
                self.assertEqual(result.status, "invalid_solution")
                self.assertIsNone(result.decision_vector)

    def test_invalid_problem_data_rejected(self):
        with self.assertRaisesRegex(ValueError, "dimensions"):
            solve_linear_program((20.0,), equality_matrix=((1.0, 1.0),), equality_rhs=(0.5,))
        with self.assertRaisesRegex(ValueError, "lower bound"):
            solve_linear_program((20.0,), bounds=((1.0, 0.0),))


class BatteryTests(unittest.TestCase):
    def setUp(self):
        self.spec = BatterySpec(2.0, 1.0, 1.0, 0.5, 0.95, 0.8, minimum_energy_mwh=0.1)

    def test_two_interval_reference_case(self):
        result = calibration_battery(load_case())
        for actual, expected in zip(result["energy_mwh"], (0.5, 1.45, 0.5), strict=True):
            self.assertAlmostEqual(actual, expected)
        self.assertAlmostEqual(result["discharge_power_mw"][1], 0.9025)
        self.assertAlmostEqual(result["gross_energy_cash_flow_eur"], 32.2)

    def test_efficiencies_over_quarter_and_hour(self):
        trajectory = simulate_battery(
            self.spec, charge_power_mw=(1, 0), discharge_power_mw=(0, 0.19), duration_hours=(0.25, 1)
        )
        self.assertAlmostEqual(trajectory[1], 0.7375)
        self.assertAlmostEqual(trajectory[2], 0.5)

    def test_infeasible_capacity_floor_power_and_terminal(self):
        cases = (
            (replace(self.spec, energy_capacity_mwh=1), (1,), (0,), "bounds"),
            (self.spec, (0,), (0.7,), "bounds"),
            (self.spec, (1.01,), (0,), "available power"),
            (replace(self.spec, terminal_energy_mwh=0.5), (1,), (0,), "terminal"),
        )
        for spec, charge, discharge, message in cases:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                simulate_battery(spec, charge_power_mw=charge, discharge_power_mw=discharge, duration_hours=(1,))

    def test_availability_inverter_simultaneity_and_existing_commitments(self):
        for message, options in (
            ("available power", {"available_power_fraction": (0.5,)}),
            ("separate intervals", {"discharge_power_mw": (0.2,)}),
            ("excludes existing", {"market_commitments": ("reserved",)}),
        ):
            baseline = dict(charge_power_mw=(0.8,), discharge_power_mw=(0,), duration_hours=(0.25,))
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                simulate_battery(self.spec, **(baseline | options))
        with self.assertRaisesRegex(ValueError, "inverter"):
            simulate_battery(
                replace(self.spec, shared_inverter_limit_mw=0.7),
                charge_power_mw=(0.8,), discharge_power_mw=(0,), duration_hours=(0.25,),
            )


class IndustrialTests(unittest.TestCase):
    def test_central_reference_compares_equal_process_energy(self):
        result = calibration_industrial(load_case())
        self.assertAlmostEqual(result["baseline"]["procurement_cost_eur"], 112)
        self.assertAlmostEqual(result["shifted"]["procurement_cost_eur"], 82)
        self.assertAlmostEqual(result["energy_only_savings_eur"], 30)
        self.assertAlmostEqual(result["baseline"]["peak_import_mw"], 0.8)
        self.assertAlmostEqual(result["shifted"]["peak_import_mw"], 1.3)
        self.assertEqual(result["baseline"]["process_energy_mwh"], result["shifted"]["process_energy_mwh"])

    def test_tighter_site_cap_changes_schedule(self):
        config = load_case()
        config["industrial"]["site_import_cap_mw"] = 1.10
        result = calibration_industrial(config)
        self.assertAlmostEqual(result["shifted"]["process_power_mw"][0], 0.8)
        self.assertAlmostEqual(result["shifted"]["process_power_mw"][1], 0.2)
        self.assertAlmostEqual(result["energy_only_savings_eur"], 18)

    def test_cheap_deadline_and_outside_window_intervals_are_excluded(self):
        spec = IndustrialSpec((0, 1, 2), (0.5, 1, 0.25), (1, 2), 1, 1, 1, 1.3,
                              (0.3, 0.3, 0.3), (40, 100, -20))
        self.assertEqual(shift_divisible_process(spec).process_power_mw, (0, 1, 0))
        for power in ((0.1, 0.95, 0), (0, 0.95, 0.2)):
            with self.assertRaisesRegex(ValueError, "window or deadline"):
                evaluate_industrial_schedule(spec, power)

    def test_invalid_industrial_power_energy_and_unsupported_constraints(self):
        spec = IndustrialSpec((0, 1), (1, 1), (0, 1), 1, 1, 1, 1, (0.3, 0.3), (40, 100))
        with self.assertRaisesRegex(ValueError, "power limit"):
            evaluate_industrial_schedule(spec, (0.8, 0.2))
        with self.assertRaisesRegex(ValueError, "specified process energy"):
            evaluate_industrial_schedule(spec, (0.5, 0.4))
        with self.assertRaisesRegex(ValueError, "specified process energy"):
            shift_divisible_process(replace(spec, process_energy_requirement_mwh=1.5))
        config = load_case()
        config["industrial"]["minimum_run_hours"] = 1
        with self.assertRaisesRegex(ValueError, "divisible"):
            calibration_industrial(config)
