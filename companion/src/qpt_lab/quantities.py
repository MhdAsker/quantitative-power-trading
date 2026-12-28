"""Unit-aware numerical references for the textbook's synthetic calculations."""

from collections.abc import Sequence
from datetime import datetime, timezone
from math import fsum, isfinite


_POWER_TO_MW = {"MW": 1.0, "kW": 0.001}
_ENERGY_TO_MWH = {"MWh": 1.0, "kWh": 0.001}


def _finite(value: float, name: str) -> float:
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


def _positive(value: float, name: str) -> float:
    if _finite(value, name) <= 0:
        raise ValueError(f"{name} must be positive")
    return value


def _nonnegative(value: float, name: str) -> float:
    if _finite(value, name) < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value


def _efficiency(value: float, name: str) -> float:
    if _positive(value, name) > 1:
        raise ValueError(f"{name} must be a fraction in (0, 1]")
    return value


def interval_duration_hours(delivery_start: datetime, delivery_end: datetime) -> float:
    """Measure elapsed time between explicitly offset-aware boundaries."""
    if delivery_start.utcoffset() is None or delivery_end.utcoffset() is None:
        raise ValueError("delivery boundaries must be offset-aware")
    elapsed = delivery_end.astimezone(timezone.utc) - delivery_start.astimezone(timezone.utc)
    return _positive(elapsed.total_seconds() / 3600, "delivery duration")


def power_to_energy(
    power: float,
    duration_hours: float,
    *,
    power_unit: str = "MW",
    energy_unit: str = "MWh",
) -> float:
    """Convert average signed power to energy over a positive elapsed duration."""
    if power_unit not in _POWER_TO_MW or energy_unit not in _ENERGY_TO_MWH:
        raise ValueError("use MW or kW for power and MWh or kWh for energy")
    hours = _positive(duration_hours, "duration")
    return _finite(
        _finite(power, "power") * _POWER_TO_MW[power_unit] / _ENERGY_TO_MWH[energy_unit] * hours,
        "energy",
    )


def aggregate_energy_mwh(
    interval_average_power_mw: Sequence[float], duration_hours: Sequence[float]
) -> float:
    """Sum interval energies on a supplied, previously validated grid."""
    if not len(interval_average_power_mw):
        raise ValueError("energy aggregation requires at least one interval")
    return fsum(
        power_to_energy(power, hours)
        for power, hours in zip(interval_average_power_mw, duration_hours, strict=True)
    )


def average_power_mw(
    interval_average_power_mw: Sequence[float], duration_hours: Sequence[float]
) -> float:
    """Divide summed energy by elapsed hours to retain an average power unit."""
    return aggregate_energy_mwh(interval_average_power_mw, duration_hours) / fsum(duration_hours)


def time_weighted_price_eur_per_mwh(
    price_eur_per_mwh: Sequence[float], duration_hours: Sequence[float]
) -> float:
    """Average prices with positive interval durations as weights."""
    numerator = fsum(
        _finite(price, "price") * _positive(hours, "duration")
        for price, hours in zip(price_eur_per_mwh, duration_hours, strict=True)
    )
    return numerator / _positive(fsum(duration_hours), "total duration")


def volume_weighted_price_eur_per_mwh(
    price_eur_per_mwh: Sequence[float], volume_mwh: Sequence[float]
) -> float:
    """Average prices over one side of trade with nonnegative energy weights."""
    numerator = fsum(
        _finite(price, "price") * _nonnegative(volume, "volume")
        for price, volume in zip(price_eur_per_mwh, volume_mwh, strict=True)
    )
    return numerator / _positive(fsum(volume_mwh), "total volume")


def capacity_factor(
    generated_energy_mwh: float, rated_power_mw: float, duration_hours: float
) -> float:
    """Measure energy relative to continuous output at the stated rating."""
    return _nonnegative(generated_energy_mwh, "generated energy") / power_to_energy(
        _positive(rated_power_mw, "rated power"), duration_hours
    )


def procurement_cost_eur(
    price_eur_per_mwh: Sequence[float], purchased_energy_mwh: Sequence[float]
) -> float:
    """Calculate energy-only expense from nonnegative imported energy."""
    if not len(price_eur_per_mwh):
        raise ValueError("procurement requires at least one priced interval")
    return fsum(
        _finite(_finite(price, "price") * _nonnegative(energy, "purchased energy"), "interval cost")
        for price, energy in zip(price_eur_per_mwh, purchased_energy_mwh, strict=True)
    )


def trade_cash_flow_eur(
    price_eur_per_mwh: float, signed_traded_energy_mwh: float, fee_eur: float = 0.0
) -> float:
    """Use signed energy, positive for purchases and negative for sales."""
    return _finite(
        -_finite(price_eur_per_mwh, "trade price") * _finite(signed_traded_energy_mwh, "traded energy")
        - _nonnegative(fee_eur, "fee"),
        "trade cash flow",
    )


def marginal_generation_cost_eur_per_mwh(
    fuel_price_eur_per_mwh_thermal: float,
    efficiency_fraction: float,
    emissions_tonnes_per_mwh_thermal: float,
    carbon_price_eur_per_tonne: float,
    variable_om_eur_per_mwh: float = 0.0,
) -> float:
    """Apply the incremental electrical conversion to fuel and carbon only."""
    fuel = _finite(fuel_price_eur_per_mwh_thermal, "fuel price")
    carbon = _finite(carbon_price_eur_per_tonne, "carbon price") * _nonnegative(
        emissions_tonnes_per_mwh_thermal, "emission intensity"
    )
    output_basis = (fuel + carbon) / _efficiency(efficiency_fraction, "electrical efficiency")
    return _finite(output_basis + _finite(variable_om_eur_per_mwh, "variable O&M"), "generation cost")
