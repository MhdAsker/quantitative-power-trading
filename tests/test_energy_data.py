"""Verify elapsed delivery intervals, revisions, ingestion and provenance."""

import importlib.util
from dataclasses import replace
from datetime import UTC, date, datetime, timedelta
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zoneinfo import ZoneInfo

from qpt_lab.energy_data import (
    EnergyRecord,
    acquire_raw,
    delivery_day_utc,
    local_time_utc,
    missing_intervals,
    normalize_unit,
    read_csv,
    read_parquet,
    validate_records,
    write_csv,
    write_parquet,
)


START = datetime(2025, 1, 1, tzinfo=UTC)
END = START + timedelta(hours=1)


def observation(**changes):
    fields = {
        "dataset_id": "DS-601", "source_id": "SRC-SYN-PRICE", "bidding_zone": "DE-LU",
        "market": "synthetic", "product": "hourly", "market_rule_version": "synthetic-1",
        "delivery_start_utc": START, "delivery_end_utc": END, "variable": "price",
        "value": -20.0, "unit": "EUR/MWh", "kind": "observation", "revision_id": "r1",
        "observed_at_utc": END, "published_at_utc": END, "available_at_utc": END,
        "retrieved_at_utc": END + timedelta(days=1),
    }
    return EnergyRecord(**{**fields, **changes})


class DeliveryClockTests(unittest.TestCase):
    def test_berlin_transition_counts_and_fold(self):
        for day, hourly, quarterly in ((date(2025, 3, 30), 23, 92), (date(2025, 10, 26), 25, 100)):
            self.assertEqual(len(delivery_day_utc(day, 60)), hourly)
            self.assertEqual(len(delivery_day_utc(day, 15)), quarterly)
        grid = delivery_day_utc(date(2025, 10, 26), 60)
        local = [start.astimezone(ZoneInfo("Europe/Berlin")) for start, _ in grid]
        self.assertEqual([stamp.fold for stamp in local if stamp.hour == 2], [0, 1])
        self.assertEqual(len({start for start, _ in grid}), 25)

    def test_naive_wall_clock_cannot_guess_fall_or_spring(self):
        fall = datetime(2025, 10, 26, 2, 15)
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            local_time_utc(fall)
        self.assertEqual(local_time_utc(fall, fold=1) - local_time_utc(fall, fold=0), timedelta(hours=1))
        with self.assertRaisesRegex(ValueError, "nonexistent"):
            local_time_utc(datetime(2025, 3, 30, 2, 15))

    def test_explicit_offset_normalizes_and_elapsed_math_uses_utc(self):
        row = observation(delivery_start_utc="2025-01-01T01:00:00+01:00")
        self.assertEqual(row.delivery_start_utc, START)
        self.assertEqual(row.duration_hours, 1)
        with self.assertRaisesRegex(ValueError, "offset"):
            observation(delivery_start_utc=datetime(2025, 1, 1))
        with self.assertRaisesRegex(ValueError, "duration"):
            observation(delivery_end_utc=START)


class DataIntakeTests(unittest.TestCase):
    def test_revision_and_clock_consistency(self):
        first = observation()
        second = replace(first, revision_id="r2", value=-25, available_at_utc=END + timedelta(minutes=5))
        self.assertEqual(validate_records([first, second]), [first, second])
        with self.assertRaisesRegex(ValueError, "duplicate revision"):
            validate_records([first, replace(first, retrieved_at_utc=END + timedelta(days=2))])
        overlap = replace(first, delivery_start_utc=START + timedelta(minutes=15))
        with self.assertRaisesRegex(ValueError, "overlapping"):
            validate_records([first, overlap])
        with self.assertRaisesRegex(ValueError, "clocks contradict"):
            observation(available_at_utc=END - timedelta(minutes=1))

    def test_market_products_and_forecast_members_are_distinct(self):
        hour = observation()
        quarter = replace(hour, product="quarter-hour", market_rule_version="new-version",
                          delivery_end_utc=START + timedelta(minutes=15))
        self.assertEqual(len(validate_records([hour, quarter])), 2)
        with self.assertRaisesRegex(ValueError, "issuance"):
            replace(hour, kind="operational_forecast", observed_at_utc=None)
        fc = replace(hour, kind="operational_forecast", observed_at_utc=None, issued_at_utc=START, member_id="m01")
        self.assertEqual(len(validate_records([fc, replace(fc, member_id="m02")])), 2)

    def test_missing_detection_does_not_fill_values(self):
        missing = observation(value=None, quality_flag="missing")
        self.assertEqual(missing_intervals([missing], START, END, 60), [(START, END)])
        self.assertEqual(missing_intervals([observation()], START, END, 60), [])
        self.assertEqual(len(missing_intervals([], START, END, 15)), 4)
        with self.assertRaisesRegex(ValueError, "align"):
            missing_intervals([observation()], START, END, 15)
        with self.assertRaisesRegex(ValueError, "null value"):
            observation(value=None)

    def test_archive_coverage_and_selected_revision_coverage_differ(self):
        earlier = observation()
        revised = observation(revision_id="r2", value=None, quality_flag="missing")
        self.assertEqual(missing_intervals([earlier, revised], START, END, 60), [])
        self.assertEqual(missing_intervals([revised], START, END, 60), [(START, END)])

    def test_units_keep_physical_dimensions_and_valid_negative_prices(self):
        self.assertEqual(normalize_unit("demand", 500, "kW"), (0.5, "MW"))
        self.assertEqual(normalize_unit("energy", 250, "kWh"), (0.25, "MWh"))
        self.assertEqual(normalize_unit("generation", 0, "MW"), (0, "MW"))
        self.assertAlmostEqual(normalize_unit("temperature", 273.15, "K")[0], 0)
        self.assertEqual(observation().value, -20.0)
        with self.assertRaisesRegex(ValueError, "expects"):
            observation(unit="MW")
        with self.assertRaisesRegex(ValueError, "finite"):
            observation(value=float("nan"))

    def test_csv_roundtrip_and_schema_failures(self):
        row = observation()
        with TemporaryDirectory() as directory:
            path = Path(directory) / "raw.csv"
            write_csv([row], path)
            self.assertEqual(read_csv(path), [row])
            csv_text = path.read_text(encoding="utf-8")
            path.write_text(csv_text.rsplit(",1.0", 1)[0] + ",2.0\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duration contradicts"):
                read_csv(path)
            path.write_text("value,value\n0,1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "column names"):
                read_csv(path)

    @unittest.skipUnless(importlib.util.find_spec("pyarrow"), "optional data group with PyArrow required")
    def test_parquet_preserves_timezone_nulls_and_version(self):
        row = observation(available_at_utc=None)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "processed.parquet"
            write_parquet([row], path)
            self.assertEqual(read_parquet(path), [row])
            self.assertIsNone(read_parquet(path)[0].available_at_utc)

    def test_mock_api_keeps_exact_payload_and_no_request_metadata(self):
        request = object()
        payload = b"synthetic,value\r\nexample,42\r\n"
        def fake_transport(received):
            self.assertIs(received, request)
            return payload
        with TemporaryDirectory() as directory:
            snapshot = acquire_raw(request, fetch=fake_transport, raw_dir=directory,
                                   dataset_id="DS-601", retrieved_at_utc=END)
            replay = acquire_raw(request, fetch=fake_transport, raw_dir=directory,
                                 dataset_id="DS-601", retrieved_at_utc=END + timedelta(minutes=1))
            self.assertEqual(snapshot.checksum_sha256, sha256(payload).hexdigest())
            self.assertEqual(snapshot.path.read_bytes(), payload)
            self.assertEqual(snapshot.path, replay.path)
            self.assertNotEqual(snapshot.retrieved_at_utc, replay.retrieved_at_utc)
            with self.assertRaisesRegex(ValueError, "invalid dataset_id"):
                acquire_raw(request, fetch=fake_transport, raw_dir=directory,
                            dataset_id="../secrets", retrieved_at_utc=END)


if __name__ == "__main__":
    unittest.main()
