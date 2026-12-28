"""Reproduce the point-in-time failure cases and small forecast diagnostics."""

import json
import unittest
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from math import nan, sqrt
from pathlib import Path

from qpt_lab.energy_data import EnergyRecord
from qpt_lab.forecasting import (
    ChronologicalSplit,
    FeatureRequest,
    TimeWindow,
    UnavailableFeature,
    point_scores,
    rolling_folds,
    rolling_history_mean,
    seasonal_persistence,
    select_feature,
    training_labels,
)
from qpt_lab.probabilistic import (
    JointScenarios,
    QuantileForecast,
    ScenarioPath,
    interval_diagnostics,
    pinball_loss,
)


START = datetime(2025, 1, 1, tzinfo=UTC)
HOUR = timedelta(hours=1)
DAY = timedelta(days=1)
FIXTURE = Path(__file__).resolve().parents[1] / "data/synthetic/probabilistic-fixture.json"


def observation(start=START, value=20, **changes):
    end = start + HOUR
    fields = {
        "dataset_id": "DS-TEST",
        "source_id": "SRC-SYNTHETIC",
        "bidding_zone": "SYNTHETIC",
        "market": "synthetic-auction",
        "product": "synthetic-hour",
        "market_rule_version": "synthetic-v1",
        "delivery_start_utc": start,
        "delivery_end_utc": end,
        "observed_at_utc": end,
        "published_at_utc": end + timedelta(minutes=5),
        "available_at_utc": end + timedelta(minutes=15),
        "retrieved_at_utc": end + DAY,
        "variable": "price",
        "value": value,
        "unit": "EUR/MWh",
        "kind": "observation",
        "revision_id": "v1",
    }
    return EnergyRecord(**(fields | changes))


class PointInTimeTests(unittest.TestCase):
    def test_receipt_not_retrieval_or_publication_controls_availability(self):
        record = observation()
        key = FeatureRequest.from_record(record)
        with self.assertRaises(UnavailableFeature):
            select_feature([record], key, START + HOUR + timedelta(minutes=10))
        with self.assertRaises(UnavailableFeature):
            select_feature([replace(record, available_at_utc=None)], key, record.retrieved_at_utc)
        with self.assertRaises(UnavailableFeature):
            select_feature([replace(record, published_at_utc=None)], key, record.retrieved_at_utc)
        self.assertEqual(select_feature([record], key, record.available_at_utc), record)

    def test_use_latest_eligible_revision_without_backfilling(self):
        initial = observation(value=20)
        latest = replace(
            initial, value=90, revision_id="v2",
            published_at_utc=START + 3 * HOUR, available_at_utc=START + 4 * HOUR,
        )
        key = FeatureRequest.from_record(initial)
        self.assertEqual(select_feature([latest, initial], key, START + 2 * HOUR).value, 20)
        self.assertEqual(select_feature([latest, initial], key, START + 4 * HOUR).value, 90)
        with self.assertRaisesRegex(UnavailableFeature, "ambiguous"):
            select_feature([latest, replace(latest, revision_id="ambiguous")], key, START + 5 * HOUR)

    def test_published_withdrawal_blocks_reuse_of_an_earlier_value(self):
        initial = observation(value=20)
        withdrawn = replace(
            initial, value=None, revision_id="withdrawn", quality_flag="missing",
            published_at_utc=START + 3 * HOUR, available_at_utc=START + 4 * HOUR,
        )
        key = FeatureRequest.from_record(initial)
        self.assertEqual(select_feature([withdrawn, initial], key, START + 3 * HOUR).value, 20)
        with self.assertRaisesRegex(UnavailableFeature, "latest eligible vintage"):
            select_feature([initial, withdrawn], key, START + 4 * HOUR)

    def test_scope_quality_and_deadline_are_enforced(self):
        row = observation()
        key = FeatureRequest.from_record(row)
        for field in ("bidding_zone", "market", "product", "market_rule_version", "source_id"):
            with self.subTest(field=field), self.assertRaises(UnavailableFeature):
                select_feature([row], replace(key, **{field: "different"}), START + 2 * HOUR)
        with self.assertRaises(UnavailableFeature):
            select_feature([replace(row, quality_flag="estimated")], key, START + 2 * HOUR)
        with self.assertRaisesRegex(ValueError, "deadline"):
            select_feature([row], key, START + 3 * HOUR, deadline=START + 2 * HOUR)

    def test_uncleared_auction_curve_is_rejected_even_with_early_reported_clocks(self):
        future = observation(
            START + 3 * HOUR, observed_at_utc=START,
            published_at_utc=START, available_at_utc=START,
        )
        request = FeatureRequest.from_record(future)
        with self.assertRaises(UnavailableFeature):
            select_feature([future], request, START + HOUR)
        later_target = request.shifted(HOUR)
        with self.assertRaises(UnavailableFeature):
            seasonal_persistence([future], [later_target], START + HOUR, lag=HOUR)

    def test_forecast_selection_is_issue_specific_and_excludes_reanalysis(self):
        early = observation(
            START + DAY, kind="operational_forecast", variable="temperature", value=9, unit="degC",
            observed_at_utc=None, issued_at_utc=START, published_at_utc=START + HOUR,
            available_at_utc=START + 2 * HOUR, member_id="control",
        )
        late = replace(
            early, value=11, issued_at_utc=START + 3 * HOUR, published_at_utc=START + 4 * HOUR,
            available_at_utc=START + 5 * HOUR,
        )
        amended_old = replace(
            early, value=-5, revision_id="amended",
            published_at_utc=START + 6 * HOUR, available_at_utc=START + 7 * HOUR,
        )
        analysis = replace(early, kind="reanalysis", issued_at_utc=None, value=16)
        key = FeatureRequest.from_record(early)
        rows = [early, late, amended_old, analysis]
        self.assertEqual(select_feature(rows, key, START + 2 * HOUR).value, 9)
        self.assertEqual(select_feature(rows, key, START + 8 * HOUR).value, 11)
        with self.assertRaises(ValueError):
            select_feature(rows, FeatureRequest.from_record(analysis), START + 8 * HOUR)
        with self.assertRaises(UnavailableFeature):
            select_feature([analysis, replace(early, member_id="other")], key, START + 8 * HOUR)

    def test_weekly_baseline_resolves_exact_utc_slots(self):
        first, second = observation(value=-5), observation(START + HOUR, value=10)
        targets = [FeatureRequest.from_record(row).shifted(7 * DAY) for row in (first, second)]
        origin = START + 7 * DAY - 2 * HOUR
        self.assertEqual(seasonal_persistence(iter([first, second]), targets, origin), (-5, 10))
        with self.assertRaises(UnavailableFeature):
            seasonal_persistence([second], targets, origin)

    def test_rolling_window_requires_every_slot(self):
        first, second = observation(), observation(START + HOUR, value=40)
        reference = FeatureRequest.from_record(first).shifted(2 * HOUR)
        origin = START + 3 * HOUR
        self.assertEqual(rolling_history_mean([first, second], reference, origin, periods=2), 30)
        with self.assertRaises(UnavailableFeature):
            rolling_history_mean([first], reference, origin, periods=2)


class TemporalSplitTests(unittest.TestCase):
    def setUp(self):
        self.split = ChronologicalSplit(
            TimeWindow(START, START + 4 * DAY),
            TimeWindow(START + 5 * DAY, START + 7 * DAY),
            TimeWindow(START + 8 * DAY, START + 10 * DAY),
        )

    def test_expanding_sliding_and_gap_preserve_scope(self):
        origins = [START + 5 * DAY, START + 6 * DAY]
        expanding = rolling_folds(self.split, origins, DAY)
        self.assertEqual(expanding[0].training_windows, (self.split.training,))
        self.assertEqual(expanding[1].training_windows[1], TimeWindow(*origins))
        sliding = rolling_folds(self.split, origins, DAY, lookback=2 * DAY, gap=HOUR)
        self.assertEqual(sliding[1].training_windows[0].start_utc, START + 4 * DAY - HOUR)
        self.assertEqual(sliding[1].training_windows[1].end_utc, origins[1] - HOUR)
        with self.assertRaises(ValueError):
            ChronologicalSplit(self.split.training, self.split.training, self.split.test)

    def test_tuning_stays_out_of_holdout_and_test_fit_is_frozen(self):
        with self.assertRaisesRegex(ValueError, "boundary"):
            rolling_folds(self.split, [self.split.test.start_utc], DAY)
        with self.assertRaisesRegex(ValueError, "boundary"):
            rolling_folds(self.split, [self.split.validation.end_utc - HOUR], 2 * HOUR)
        origins = [START + 8 * DAY, START + 9 * DAY]
        final = rolling_folds(self.split, origins, DAY, stage="test")
        for fold in final:
            self.assertEqual(fold.fit_cutoff_utc, self.split.test.start_utc)
            self.assertEqual(fold.training_windows, (self.split.training, self.split.validation))

    def test_positive_lead_allows_pre_delivery_origin_without_releasing_test_labels(self):
        origins = [START + 8 * DAY - 2 * HOUR, START + 9 * DAY - 2 * HOUR]
        folds = rolling_folds(self.split, origins, DAY, stage="test", lead=2 * HOUR)
        self.assertEqual(folds[0].evaluation_window.start_utc, self.split.test.start_utc)
        self.assertEqual(folds[0].forecast_origin_utc, origins[0])
        self.assertEqual({fold.fit_cutoff_utc for fold in folds}, {origins[0]})
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            rolling_folds(self.split, origins, DAY, stage="test", lead=-HOUR)

    def test_fit_label_has_its_own_receipt_cutoff(self):
        fold = rolling_folds(self.split, [self.split.validation.start_utc], DAY)[0]
        settled = observation(value=23)
        late_label = observation(
            value=77, available_at_utc=START + 6 * DAY, retrieved_at_utc=START + 6 * DAY,
        )
        request = FeatureRequest.from_record(settled)
        self.assertEqual(training_labels([settled], [request], fold), (settled,))
        with self.assertRaises(UnavailableFeature):
            training_labels([late_label], [request], fold)
        with self.assertRaisesRegex(ValueError, "fit windows"):
            training_labels([settled], [request.shifted(8 * DAY)], fold)


class ForecastDiagnosticsTests(unittest.TestCase):
    def test_scores_allow_negative_and_zero_prices_without_dividing_by_price(self):
        result = point_scores([-5, 0, 10], [-7, 1, 10], benchmark=[0, 0, 0])
        self.assertAlmostEqual(result["mae"], 1)
        self.assertAlmostEqual(result["rmse"], sqrt(5 / 3))
        self.assertAlmostEqual(result["bias"], 1 / 3)
        self.assertAlmostEqual(result["relative_mae"], 0.2)
        for observed, forecast in (([], []), ([1], [1, 2]), ([nan], [2])):
            with self.subTest(observed=observed), self.assertRaises(ValueError):
                point_scores(observed, forecast)
        with self.assertRaisesRegex(ValueError, "zero benchmark"):
            point_scores([0], [1], benchmark=[0])

    def test_pinball_weights_and_inclusive_interval_boundaries(self):
        self.assertAlmostEqual(pinball_loss([0, 2], [1, 1], 0.9), 0.5)
        self.assertAlmostEqual(pinball_loss([2], [1], 0.9), 0.9)
        with self.assertRaises(ValueError):
            pinball_loss([0], [1], 1)
        self.assertEqual(interval_diagnostics([0, 1], [0, 0], [1, 1])["coverage"], 1)
        with self.assertRaises(ValueError):
            interval_diagnostics([0], [1], [0])

    def test_synthetic_cases_separate_coverage_crossing_and_joint_dependence(self):
        fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        examples = fixture["interval_examples"]
        realized = examples["realized"]
        narrow = interval_diagnostics(realized, **examples["narrow"])
        wide = interval_diagnostics(realized, **examples["wide"])
        self.assertLess(narrow["coverage"], examples["nominal_coverage_fraction"])
        self.assertGreater(wide["coverage"], examples["nominal_coverage_fraction"])
        self.assertLess(narrow["mean_width"], wide["mean_width"])
        target = FeatureRequest.from_record(observation()).shifted(HOUR)
        qf = QuantileForecast(START, target, **fixture["crossing_example"])
        self.assertEqual(qf.crossing_pairs(), ((0.5, 0.9),))
        self.assertEqual(qf.horizon_hours, 1.0)
        targets = [target, target.shifted(HOUR)]
        same, opposite = (
            JointScenarios(START, targets, [ScenarioPath(**row) for row in paths])
            for paths in fixture["dependence_examples"].values()
        )
        for coordinate in range(len(targets)):
            self.assertEqual(
                sorted(path.values[coordinate] for path in same.paths),
                sorted(path.values[coordinate] for path in opposite.paths),
            )
        self.assertEqual({sum(path.values) for path in same.paths}, {-20, 20})
        self.assertEqual({sum(path.values) for path in opposite.paths}, {0})
        with self.assertRaisesRegex(ValueError, "sum to one"):
            JointScenarios(START, targets, [same.paths[0]])
        with self.assertRaisesRegex(ValueError, "every target"):
            JointScenarios(START, targets, [ScenarioPath("short", 1.0, [0])])
        with self.assertRaisesRegex(ValueError, "ordered"):
            JointScenarios(START, targets[::-1], same.paths)
