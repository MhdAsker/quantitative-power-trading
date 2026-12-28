"""Synthetic, grid-side battery and divisible industrial process references."""

from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from math import fsum, isclose

from .quantities import (
    _efficiency,
    _finite,
    _nonnegative,
    _positive,
    aggregate_energy_mwh,
    power_to_energy,
    procurement_cost_eur,
    trade_cash_flow_eur,
)


_TOLERANCE = 1e-9


@dataclass(frozen=True)
class BatterySpec:
    energy_capacity_mwh: float
    charge_power_limit_mw: float
    discharge_power_limit_mw: float
    initial_energy_mwh: float
    charge_efficiency_fraction: float
    discharge_efficiency_fraction: float
    minimum_energy_mwh: float = 0.0
    terminal_energy_mwh: float | None = None
    shared_inverter_limit_mw: float | None = None

    def __post_init__(self):
        _positive(self.energy_capacity_mwh, "energy capacity")
        _positive(self.charge_power_limit_mw, "charging power limit")
        _positive(self.discharge_power_limit_mw, "discharging power limit")
        _efficiency(self.charge_efficiency_fraction, "charging efficiency")
        _efficiency(self.discharge_efficiency_fraction, "discharging efficiency")
        _nonnegative(self.minimum_energy_mwh, "minimum stored energy")
        if self.shared_inverter_limit_mw is not None:
            _positive(self.shared_inverter_limit_mw, "inverter limit")
        self.check_energy(self.initial_energy_mwh, "initial stored energy", tolerance=0.0)
        if self.terminal_energy_mwh is not None:
            self.check_energy(self.terminal_energy_mwh, "required terminal stored energy", tolerance=0.0)

    def check_energy(self, energy_mwh: float, name: str, *, tolerance: float = _TOLERANCE) -> None:
        if not (
            self.minimum_energy_mwh - tolerance
            <= _finite(energy_mwh, name)
            <= self.energy_capacity_mwh + tolerance
        ):
            raise ValueError(f"{name} outside stored-energy bounds")


def simulate_battery(
    spec: BatterySpec,
    *,
    charge_power_mw: Sequence[float],
    discharge_power_mw: Sequence[float],
    duration_hours: Sequence[float],
    available_power_fraction: Sequence[float] | None = None,
    market_commitments: Sequence[object] = (),
) -> tuple[float, ...]:
    """Carry one physical energy state through constant-power delivery intervals."""
    if len(market_commitments):
        raise ValueError("the energy-only model excludes existing market commitments")
    if not len(duration_hours):
        raise ValueError("battery simulation requires at least one interval")
    availability = (
        (1.0,) * len(duration_hours) if available_power_fraction is None else available_power_fraction
    )
    trajectory = [spec.initial_energy_mwh]
    for charge, discharge, hours, available in zip(
        charge_power_mw, discharge_power_mw, duration_hours, availability, strict=True
    ):
        _nonnegative(charge, "charge power")
        _nonnegative(discharge, "discharge power")
        if not 0 <= _finite(available, "available power fraction") <= 1:
            raise ValueError("available power fraction outside [0, 1]")
        if charge > 0 and discharge > 0:
            raise ValueError("charging and discharging must use separate intervals")
        if (
            charge > available * spec.charge_power_limit_mw
            or discharge > available * spec.discharge_power_limit_mw
        ):
            raise ValueError("dispatch exceeds available power")
        if spec.shared_inverter_limit_mw is not None and (
            charge + discharge > available * spec.shared_inverter_limit_mw
        ):
            raise ValueError("dispatch exceeds available inverter power")
        energy_mwh = (
            trajectory[-1]
            + spec.charge_efficiency_fraction * power_to_energy(charge, hours)
            - power_to_energy(discharge, hours) / spec.discharge_efficiency_fraction
        )
        spec.check_energy(energy_mwh, "dispatch")
        trajectory.append(energy_mwh)
    if spec.terminal_energy_mwh is not None and not isclose(
        trajectory[-1], spec.terminal_energy_mwh, abs_tol=_TOLERANCE, rel_tol=0.0
    ):
        raise ValueError("terminal stored energy does not meet the stated condition")
    return tuple(trajectory)


@dataclass(frozen=True)
class IndustrialSpec:
    intervals: tuple[int, ...]
    duration_hours: tuple[float, ...]
    eligible_process_intervals: tuple[int, ...]
    deadline_after_interval: int
    process_energy_requirement_mwh: float
    process_power_cap_mw: float
    site_import_cap_mw: float
    nonshiftable_power_mw: tuple[float, ...]
    price_eur_per_mwh: tuple[float, ...]

    def __post_init__(self):
        if not self.intervals or self.intervals != tuple(sorted(set(self.intervals))):
            raise ValueError("interval identifiers must be unique and increasing")
        intervals = set(self.intervals)
        if self.deadline_after_interval not in intervals:
            raise ValueError("deadline must refer to an interval on the delivery grid")
        if not intervals.issuperset(self.eligible_process_intervals):
            raise ValueError("operating windows must refer to intervals on the delivery grid")
        _nonnegative(self.process_energy_requirement_mwh, "process energy requirement")
        _nonnegative(self.process_power_cap_mw, "process power cap")
        _nonnegative(self.site_import_cap_mw, "site import cap")
        for _, duration, fixed, price in zip(
            self.intervals, self.duration_hours, self.nonshiftable_power_mw,
            self.price_eur_per_mwh, strict=True,
        ):
            _positive(duration, "duration")
            if _nonnegative(fixed, "nonshiftable power") > self.site_import_cap_mw:
                raise ValueError("nonshiftable power exceeds the site import cap")
            _finite(price, "energy price")

    def process_limit(self, interval: int, fixed_mw: float) -> float:
        if interval > self.deadline_after_interval or interval not in self.eligible_process_intervals:
            return 0.0
        return min(self.process_power_cap_mw, self.site_import_cap_mw - fixed_mw)


@dataclass(frozen=True)
class IndustrialSchedule:
    process_power_mw: tuple[float, ...]
    import_power_mw: tuple[float, ...]
    process_energy_mwh: float
    import_energy_mwh: float
    peak_import_mw: float
    procurement_cost_eur: float


def evaluate_industrial_schedule(
    spec: IndustrialSpec, process_power_mw: Sequence[float]
) -> IndustrialSchedule:
    """Verify a schedule against power, eligibility, deadline and energy service."""
    process_power_mw = tuple(process_power_mw)
    imported_mw = []
    for interval, fixed, process in zip(
        spec.intervals, spec.nonshiftable_power_mw, process_power_mw, strict=True
    ):
        _nonnegative(process, "process power")
        process_limit = spec.process_limit(interval, fixed)
        if process > 0 and (
            interval not in spec.eligible_process_intervals or interval > spec.deadline_after_interval
        ):
            raise ValueError(f"process runs outside its operating window or deadline at {interval}")
        if process > process_limit + _TOLERANCE:
            raise ValueError(f"process or site power limit exceeded at {interval}")
        imported_mw.append(fixed + process)
    process_energy = aggregate_energy_mwh(process_power_mw, spec.duration_hours)
    if not isclose(process_energy, spec.process_energy_requirement_mwh, abs_tol=_TOLERANCE, rel_tol=0.0):
        raise ValueError("schedule does not serve the specified process energy")
    imported_mwh = [
        power_to_energy(power, hours)
        for power, hours in zip(imported_mw, spec.duration_hours, strict=True)
    ]
    return IndustrialSchedule(
        process_power_mw, tuple(imported_mw), process_energy, fsum(imported_mwh), max(imported_mw),
        procurement_cost_eur(spec.price_eur_per_mwh, imported_mwh),
    )


def shift_divisible_process(spec: IndustrialSpec) -> IndustrialSchedule:
    """Fill eligible intervals by increasing price for a single divisible job."""
    pending_mwh = spec.process_energy_requirement_mwh
    process_mw = [0.0] * len(spec.intervals)
    cheapest_first = sorted(range(len(spec.intervals)), key=spec.price_eur_per_mwh.__getitem__)
    for index in cheapest_first:
        if pending_mwh <= 0:
            break
        hours = spec.duration_hours[index]
        limit = spec.process_limit(spec.intervals[index], spec.nonshiftable_power_mw[index])
        allocated_mwh = min(pending_mwh, power_to_energy(limit, hours))
        process_mw[index] = allocated_mwh / hours
        pending_mwh -= allocated_mwh
    return evaluate_industrial_schedule(spec, process_mw)


def calibration_battery(config: Mapping) -> dict:
    """Reproduce the two-interval grid-side cash and closed inventory example."""
    case = config["battery"]
    if len(case["intervals"]) != 2 or case["terminal_energy_mwh"] != case["initial_energy_mwh"]:
        raise ValueError("the calibration uses two intervals and equal opening and closing energy")
    if case.get("degradation_assumptions", "excluded") != "excluded":
        raise ValueError("the calibration omits degradation")
    rated_power_mw = _positive(case["rated_power_mw"], "rated power")
    charge_limit_mw = case.get("charge_power_limit_mw", rated_power_mw)
    discharge_limit_mw = case.get("discharge_power_limit_mw", rated_power_mw)
    if max(charge_limit_mw, discharge_limit_mw) > rated_power_mw:
        raise ValueError("directional power limits cannot exceed rated power")
    spec = BatterySpec(
        energy_capacity_mwh=case["energy_capacity_mwh"],
        minimum_energy_mwh=case["minimum_energy_mwh"],
        charge_power_limit_mw=charge_limit_mw,
        discharge_power_limit_mw=discharge_limit_mw,
        initial_energy_mwh=case["initial_energy_mwh"],
        terminal_energy_mwh=case["terminal_energy_mwh"],
        charge_efficiency_fraction=case["charge_efficiency"],
        discharge_efficiency_fraction=case["discharge_efficiency"],
        shared_inverter_limit_mw=case.get("shared_inverter_limit_mw"),
    )
    duration_hours = (case["interval_duration_hours"],) * 2
    charge = (spec.charge_power_limit_mw, 0.0)
    discharge = (0.0, charge[0] * spec.charge_efficiency_fraction * spec.discharge_efficiency_fraction)
    energy_mwh = simulate_battery(
        spec, charge_power_mw=charge, discharge_power_mw=discharge, duration_hours=duration_hours,
        available_power_fraction=case.get("available_power_fraction"),
        market_commitments=case.get("market_commitments", ()),
    )
    cash_eur = fsum(
        trade_cash_flow_eur(price, power_to_energy(consumed - injected, hours))
        for price, consumed, injected, hours in zip(
            case["price_eur_per_mwh"], charge, discharge, duration_hours, strict=True
        )
    )
    return {
        "data_basis": "synthetic",
        "case_version": config["version"],
        "duration_hours": duration_hours,
        "charge_power_mw": charge,
        "discharge_power_mw": discharge,
        "energy_mwh": energy_mwh,
        "round_trip_efficiency_fraction": spec.charge_efficiency_fraction * spec.discharge_efficiency_fraction,
        "gross_energy_cash_flow_eur": cash_eur,
        "idle_gross_energy_cash_flow_eur": 0.0,
    }


def calibration_industrial(config: Mapping) -> dict:
    """Compare two feasible schedules using identical production and meter boundaries."""
    case = config["industrial"]
    if any(case.get(field) for field in (
        "curtailable_consumption", "minimum_run_hours", "behind_the_meter_generation", "storage_asset"
    )):
        raise ValueError("calibration supports a divisible process with fixed load and no other assets")
    if case.get("production_service", "one unchanged divisible job") != "one unchanged divisible job":
        raise ValueError("calibration requires equivalent production service")
    if case.get("procurement_basis", "energy_only") != "energy_only":
        raise ValueError("calibration supports energy-only procurement")
    intervals = tuple(case["intervals"])
    spec = IndustrialSpec(
        intervals=intervals,
        duration_hours=(case["interval_duration_hours"],) * len(intervals),
        eligible_process_intervals=tuple(case["eligible_process_intervals"]),
        deadline_after_interval=case["deadline_after_interval"],
        process_energy_requirement_mwh=case["process_energy_requirement_mwh"],
        process_power_cap_mw=case["process_power_cap_mw"],
        site_import_cap_mw=case["site_import_cap_mw"],
        nonshiftable_power_mw=tuple(case["nonshiftable_power_mw"]),
        price_eur_per_mwh=tuple(case["price_eur_per_mwh"]),
    )
    baseline = evaluate_industrial_schedule(spec, case["baseline_process_power_mw"])
    shifted = shift_divisible_process(spec)
    return {
        "data_basis": "synthetic",
        "case_version": config["version"],
        "baseline": asdict(baseline),
        "shifted": asdict(shifted),
        "energy_only_savings_eur": baseline.procurement_cost_eur - shifted.procurement_cost_eur,
    }
