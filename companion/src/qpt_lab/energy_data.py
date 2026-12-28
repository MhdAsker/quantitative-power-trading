"""Canonical interval data and offline-first intake for the research laboratory."""

import csv
from collections import defaultdict
from collections.abc import Callable, Iterable, Mapping
from dataclasses import asdict, dataclass, fields
from datetime import UTC, date, datetime, time, timedelta
from hashlib import sha256
from math import isclose, isfinite
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from zoneinfo import ZoneInfo


_DATASET_ID = re.compile(r"DS-[A-Z0-9]+(?:-[A-Z0-9]+)*")
_CLOCKS = (
    "delivery_start_utc", "delivery_end_utc", "retrieved_at_utc", "published_at_utc",
    "available_at_utc", "issued_at_utc", "observed_at_utc", "decision_time_utc",
)
_IDENTIFIERS = (
    "dataset_id", "source_id", "bidding_zone", "market", "product",
    "market_rule_version", "variable", "kind", "revision_id",
)
_VARIABLE_UNITS = {
    "price": "EUR/MWh", "imbalance_price": "EUR/MWh", "balancing_energy_price": "EUR/MWh",
    "balancing_capacity_price": "EUR/MW", "capacity_rate": "EUR/MW/h",
    "demand": "MW", "generation": "MW", "wind_generation": "MW", "solar_generation": "MW",
    "conventional_generation": "MW", "available_capacity": "MW", "installed_capacity": "MW",
    "outage_capacity": "MW", "physical_flow": "MW", "scheduled_exchange": "MW",
    "net_position": "MW", "balancing_activation": "MW", "energy": "MWh", "load_energy": "MWh",
    "stored_energy": "MWh", "temperature": "degC", "wind_speed": "m/s", "irradiance": "W/m2",
    "fuel_price": "EUR/MWh_fuel", "carbon_price": "EUR/tCO2",
}
_SCALE = {("kW", "MW"): 0.001, ("kWh", "MWh"): 0.001, ("GW", "MW"): 1000, ("GWh", "MWh"): 1000}


def parse_utc(value: datetime | str) -> datetime:
    """Normalize an explicit-offset timestamp without guessing a timezone."""
    stamp = datetime.fromisoformat(value) if isinstance(value, str) else value
    if not isinstance(stamp, datetime) or stamp.utcoffset() is None:
        raise ValueError("timestamp needs an explicit UTC offset")
    return stamp.astimezone(UTC)


def local_time_utc(stamp: datetime, zone: str = "Europe/Berlin", *, fold: int | None = None) -> datetime:
    """Resolve a wall clock, rejecting gaps and requiring a fold at a repeated time."""
    if stamp.tzinfo is not None or fold not in (None, 0, 1):
        raise ValueError("provide a naive wall clock and fold of 0 or 1 when required")
    timezone = ZoneInfo(zone)
    alternatives = {}
    for candidate_fold in (0, 1):
        local = stamp.replace(tzinfo=timezone, fold=candidate_fold)
        candidate = local.astimezone(UTC)
        round_trip = candidate.astimezone(timezone)
        if round_trip.replace(tzinfo=None) == stamp and round_trip.fold == candidate_fold:
            alternatives[candidate_fold] = candidate
    if not alternatives:
        raise ValueError("nonexistent local timestamp")
    if fold is None and len(alternatives) > 1:
        raise ValueError("ambiguous local timestamp requires fold")
    if fold is not None and fold not in alternatives:
        raise ValueError("fold is incompatible with the local timestamp")
    return next(iter(alternatives.values())) if fold is None else alternatives[fold]


def _grid(start: datetime, end: datetime, minutes: int) -> list[tuple[datetime, datetime]]:
    start, end = parse_utc(start), parse_utc(end)
    if type(minutes) is not int or minutes <= 0 or end <= start:
        raise ValueError("grid requires a positive integer step and chronological bounds")
    step = timedelta(minutes=minutes)
    if (end - start) % step:
        raise ValueError("grid interval count is not integral")
    return [(start + i * step, start + (i + 1) * step) for i in range((end - start) // step)]


def delivery_day_utc(day: date, minutes: int, zone: str = "Europe/Berlin") -> list[tuple[datetime, datetime]]:
    """Enumerate elapsed intervals between two local midnights."""
    start = local_time_utc(datetime.combine(day, time()), zone)
    end = local_time_utc(datetime.combine(day + timedelta(days=1), time()), zone)
    return _grid(start, end, minutes)


def normalize_unit(variable: str, value: float | None, unit: str) -> tuple[float | None, str]:
    """Normalize compatible magnitudes while retaining their physical dimension."""
    if variable not in _VARIABLE_UNITS:
        raise ValueError(f"unregistered variable {variable}")
    canonical = _VARIABLE_UNITS[variable]
    if unit != canonical and (unit, canonical) not in _SCALE and (unit, canonical) != ("K", "degC"):
        raise ValueError(f"{variable} expects {canonical}, received {unit}")
    if value is None:
        return None, canonical
    if isinstance(value, bool):
        raise ValueError("boolean is not a measurement")
    number = float(value)
    if (unit, canonical) == ("K", "degC"):
        number -= 273.15
    number *= _SCALE.get((unit, canonical), 1.0)
    if not isfinite(number):
        raise ValueError("value must be finite or explicitly missing")
    return number, canonical


@dataclass(frozen=True, kw_only=True)
class EnergyRecord:
    """One native delivery interval, typed separately from its information clocks."""

    dataset_id: str
    source_id: str
    bidding_zone: str
    market: str
    product: str
    market_rule_version: str
    delivery_start_utc: datetime
    delivery_end_utc: datetime
    variable: str
    value: float | None
    unit: str
    kind: str
    revision_id: str
    retrieved_at_utc: datetime
    published_at_utc: datetime | None = None
    available_at_utc: datetime | None = None
    issued_at_utc: datetime | None = None
    observed_at_utc: datetime | None = None
    decision_time_utc: datetime | None = None
    member_id: str | None = None
    quality_flag: str = "valid"

    def __post_init__(self) -> None:
        for field in _IDENTIFIERS:
            item = getattr(self, field)
            if not isinstance(item, str) or not item or item != item.strip():
                raise ValueError(f"{field} must have a nonempty identifier without surrounding whitespace")
        if not _DATASET_ID.fullmatch(self.dataset_id):
            raise ValueError("invalid dataset_id")
        if self.member_id is not None and (
            not isinstance(self.member_id, str) or not self.member_id or self.member_id != self.member_id.strip()
        ):
            raise ValueError("invalid member_id")
        if self.kind not in {"observation", "operational_forecast", "reanalysis"}:
            raise ValueError("invalid kind")
        for index, field in enumerate(_CLOCKS):
            item = getattr(self, field)
            if index < 3 or item is not None:
                try:
                    object.__setattr__(self, field, parse_utc(item))
                except ValueError as exc:
                    raise ValueError(f"{field}: {exc}") from exc
        if self.delivery_end_utc <= self.delivery_start_utc:
            raise ValueError("delivery must have positive elapsed duration")
        self._validate_information_clocks()
        if self.quality_flag not in {"valid", "estimated", "suspect", "missing"}:
            raise ValueError("invalid quality flag")
        if (self.value is None) != (self.quality_flag == "missing"):
            raise ValueError("only missing records have a null value")
        clean_value, clean_unit = normalize_unit(self.variable, self.value, self.unit)
        object.__setattr__(self, "value", clean_value)
        object.__setattr__(self, "unit", clean_unit)

    def _validate_information_clocks(self) -> None:
        if self.kind == "operational_forecast":
            if self.issued_at_utc is None or self.observed_at_utc is not None:
                raise ValueError("operational forecast needs issuance and no observation timestamp")
        elif self.issued_at_utc is not None:
            raise ValueError("only operational forecasts use issued_at_utc")
        elif self.kind == "observation" and self.observed_at_utc is None:
            raise ValueError("observation needs an observation timestamp")
        known_clocks = [
            stamp for stamp in (
                self.issued_at_utc or self.observed_at_utc, self.published_at_utc,
                self.available_at_utc, self.retrieved_at_utc,
            ) if stamp is not None
        ]
        if known_clocks != sorted(known_clocks):
            raise ValueError("event or issue, publication, availability and retrieval clocks contradict")

    @property
    def duration_hours(self) -> float:
        return (self.delivery_end_utc - self.delivery_start_utc).total_seconds() / 3600

    @property
    def series_key(self) -> tuple[str | None, ...]:
        return (
            self.dataset_id, self.source_id, self.bidding_zone, self.market, self.product,
            self.market_rule_version, self.variable, self.kind, self.member_id,
        )

    @property
    def interval(self) -> tuple[datetime, datetime]:
        return self.delivery_start_utc, self.delivery_end_utc

    @classmethod
    def from_mapping(cls, row: Mapping) -> "EnergyRecord":
        supplied = {key: (None if item == "" else item) for key, item in row.items()}
        duration = supplied.pop("duration_hours", None)
        try:
            record = cls(**supplied)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"invalid energy record: {exc}") from exc
        if duration is not None and not isclose(float(duration), record.duration_hours, rel_tol=0, abs_tol=1e-10):
            raise ValueError("supplied interval duration contradicts UTC boundaries")
        return record


def validate_records(rows: Iterable[EnergyRecord]) -> list[EnergyRecord]:
    """Reject duplicate revisions and overlaps, retaining distinct vintages."""
    items = list(rows)
    identities = set()
    intervals = defaultdict(set)
    for row in items:
        if not isinstance(row, EnergyRecord):
            raise ValueError("requires EnergyRecord values")
        identity = (row.series_key, row.interval, row.issued_at_utc, row.revision_id)
        if identity in identities:
            raise ValueError(f"duplicate revision {row.revision_id} for {row.series_key} at {row.interval[0]}")
        identities.add(identity)
        intervals[row.series_key].add(row.interval)
    for series, bounds in intervals.items():
        ordered = sorted(bounds)
        if any(end > following_start for (_, end), (following_start, _) in zip(ordered, ordered[1:])):
            raise ValueError(f"overlapping delivery intervals in {series}")
    return items


def missing_intervals(
    rows: Iterable[EnergyRecord], start: datetime, end: datetime, minutes: int
) -> list[tuple[datetime, datetime]]:
    """Report intervals without any usable supplied vintage on a declared native grid.

    Select revisions before calling for a decision-specific coverage check.
    """
    items = validate_records(rows)
    if len({item.series_key for item in items}) > 1:
        raise ValueError("missing interval check needs exactly one series")
    expected = _grid(start, end, minutes)
    expected_set = set(expected)
    if any(item.interval not in expected_set for item in items):
        raise ValueError("records do not align to the declared grid or bounds")
    present = {item.interval for item in items if item.quality_flag in {"valid", "estimated"}}
    return [interval for interval in expected if interval not in present]


_COLUMNS = tuple(field.name for field in fields(EnergyRecord)) + ("duration_hours",)
_REQUIRED = set(_IDENTIFIERS) | set(_CLOCKS[:3]) | {"unit", "value"}


def read_csv(path: str | Path) -> list[EnergyRecord]:
    """Read canonical comma-separated input. Vendor-specific parsing happens upstream."""
    rows = []
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        header = reader.fieldnames or []
        if not _REQUIRED.issubset(header) or set(header) - set(_COLUMNS) or len(set(header)) != len(header):
            raise ValueError("CSV has missing, extra or duplicate column names")
        for number, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"CSV record {number} has unexpected field count")
            try:
                rows.append(EnergyRecord.from_mapping(row))
            except ValueError as exc:
                raise ValueError(f"CSV record {number}: {exc}") from exc
    return validate_records(rows)


def _record_data(row: EnergyRecord) -> dict:
    return {**asdict(row), "duration_hours": row.duration_hours}


def write_csv(rows: Iterable[EnergyRecord], path: str | Path) -> None:
    items = validate_records(rows)
    with Path(path).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=_COLUMNS, lineterminator="\n")
        writer.writeheader()
        for item in items:
            writer.writerow({
                key: value.isoformat() if isinstance(value, datetime) else value
                for key, value in _record_data(item).items()
            })


def _arrow_schema():
    import pyarrow as pa

    nonnullable = (_REQUIRED - {"value"}) | {"duration_hours", "quality_flag"}
    return pa.schema([
        pa.field(
            name,
            pa.timestamp("us", tz="UTC") if name in _CLOCKS
            else pa.float64() if name in {"duration_hours", "value"} else pa.string(),
            nullable=name not in nonnullable,
        )
        for name in _COLUMNS
    ], metadata={b"qpt_energy_schema": b"1"})


def write_parquet(rows: Iterable[EnergyRecord], path: str | Path) -> None:
    """Write typed UTC timestamps and a versioned Arrow schema."""
    import pyarrow as pa
    import pyarrow.parquet as pq

    table = pa.Table.from_pylist(list(map(_record_data, validate_records(rows))), schema=_arrow_schema())
    pq.write_table(table, path)


def read_parquet(path: str | Path) -> list[EnergyRecord]:
    import pyarrow.parquet as pq

    table = pq.ParquetFile(path).read()
    if not table.schema.equals(_arrow_schema(), check_metadata=True):
        raise ValueError("Parquet schema or contract version mismatch")
    return validate_records(EnergyRecord.from_mapping(row) for row in table.to_pylist())


@dataclass(frozen=True)
class RawSnapshot:
    path: Path
    dataset_id: str
    checksum_sha256: str
    retrieved_at_utc: datetime


def acquire_raw(
    request: object, *, fetch: Callable[[object], bytes], raw_dir: str | Path,
    dataset_id: str, retrieved_at_utc: datetime,
) -> RawSnapshot:
    """Persist exact response bytes under their digest using an injected transport."""
    if not isinstance(dataset_id, str) or not _DATASET_ID.fullmatch(dataset_id):
        raise ValueError("invalid dataset_id for raw snapshot path")
    retrieved = parse_utc(retrieved_at_utc)
    payload = fetch(request)
    if not isinstance(payload, bytes) or not payload:
        raise ValueError("transport must return nonempty raw bytes")
    checksum = sha256(payload).hexdigest()
    directory = Path(raw_dir) / dataset_id
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{checksum}.bin"
    staged = None
    try:
        with NamedTemporaryFile(dir=directory, delete=False) as stream:
            staged = Path(stream.name)
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(staged, target)
        except FileExistsError:
            if target.read_bytes() != payload:
                raise ValueError("existing raw snapshot differs from its address")
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)
    return RawSnapshot(target, dataset_id, checksum, retrieved)
