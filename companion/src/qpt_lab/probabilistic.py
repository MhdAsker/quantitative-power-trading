"""Probabilistic coordinates and small diagnostics for the teaching laboratory."""

from dataclasses import dataclass
from datetime import datetime
from math import fsum, isclose, isfinite
from statistics import fmean
from typing import Sequence

from .energy_data import parse_utc
from .forecasting import FeatureRequest, _finite_pairs


def _level(level: float) -> None:
    if not 0 < level < 1:
        raise ValueError("quantile level must lie strictly between zero and one")


@dataclass(frozen=True)
class QuantileForecast:
    """Marginal quantiles for one target and one forecast origin."""

    forecast_origin_utc: datetime
    target: FeatureRequest
    levels: tuple[float, ...]
    predicted_quantiles: tuple[float, ...]

    def __post_init__(self) -> None:
        origin = parse_utc(self.forecast_origin_utc)
        if origin > self.target.delivery_start_utc:
            raise ValueError("forecast origin must precede or equal the start of delivery")
        object.__setattr__(self, "forecast_origin_utc", origin)
        object.__setattr__(self, "levels", tuple(self.levels))
        object.__setattr__(self, "predicted_quantiles", tuple(self.predicted_quantiles))
        pairs = _finite_pairs(self.levels, self.predicted_quantiles)
        for level, _ in pairs:
            _level(level)
        if any(a >= b for a, b in zip(self.levels, self.levels[1:])):
            raise ValueError("quantile levels must be unique and strictly increasing")

    @property
    def horizon_hours(self) -> float:
        return (self.target.delivery_start_utc - self.forecast_origin_utc).total_seconds() / 3600

    def crossing_pairs(self) -> tuple[tuple[float, float], ...]:
        """Adjacent level pairs whose predictions decrease as the level rises."""

        return tuple(
            (self.levels[index - 1], self.levels[index])
            for index in range(1, len(self.levels))
            if self.predicted_quantiles[index - 1] > self.predicted_quantiles[index]
        )


@dataclass(frozen=True)
class ScenarioPath:
    """One joint path. Its probability applies to the whole trajectory."""

    scenario_id: str
    scenario_probability: float
    values: tuple[float, ...]

    def __post_init__(self) -> None:
        if not self.scenario_id.strip() or not 0 <= self.scenario_probability <= 1:
            raise ValueError("a scenario needs a unique identifier and a probability in [0, 1]")
        object.__setattr__(self, "values", tuple(self.values))
        if not self.values or any(not isfinite(value) for value in self.values):
            raise ValueError("a scenario needs a nonempty finite trajectory")


@dataclass(frozen=True)
class JointScenarios:
    """All paths share one origin and the same ordered target coordinates."""

    forecast_origin_utc: datetime
    targets: tuple[FeatureRequest, ...]
    paths: tuple[ScenarioPath, ...]

    def __post_init__(self) -> None:
        origin = parse_utc(self.forecast_origin_utc)
        object.__setattr__(self, "targets", tuple(self.targets))
        object.__setattr__(self, "paths", tuple(self.paths))
        if not self.targets or len(set(self.targets)) != len(self.targets):
            raise ValueError("specify each target coordinate exactly once")
        if any(target.delivery_start_utc < origin for target in self.targets):
            raise ValueError("forecast targets must begin at or after the origin")
        if any(a.delivery_start_utc > b.delivery_start_utc for a, b in zip(self.targets, self.targets[1:])):
            raise ValueError("scenario targets must be ordered by delivery start")
        object.__setattr__(self, "forecast_origin_utc", origin)
        if not self.paths or len({path.scenario_id for path in self.paths}) != len(self.paths):
            raise ValueError("scenario IDs must be unique and the set must not be empty")
        if any(len(path.values) != len(self.targets) for path in self.paths):
            raise ValueError("all scenarios must contain every target coordinate")
        if not isclose(fsum(path.scenario_probability for path in self.paths), 1.0,
                       rel_tol=0.0, abs_tol=1e-12):
            raise ValueError("scenario probabilities must sum to one")


def pinball_loss(
    realized: Sequence[float], predicted: Sequence[float], level: float,
) -> float:
    """Mean quantile loss for paired outcomes at one declared level."""

    _level(level)
    return fmean(level * (a - b) if a >= b else (1 - level) * (b - a)
                 for a, b in _finite_pairs(realized, predicted))


def interval_diagnostics(
    realized: Sequence[float],
    lower: Sequence[float],
    upper: Sequence[float],
) -> dict[str, float]:
    """Empirical inclusive coverage fraction and average width in target units."""

    limits = _finite_pairs(lower, upper)
    _finite_pairs(realized, lower)
    if any(low > high for low, high in limits):
        raise ValueError("each interval must have its lower bound at or below its upper bound")
    return {
        "coverage": fmean(
            low <= value <= high for value, (low, high) in zip(realized, limits, strict=True)
        ),
        "mean_width": fmean(high - low for low, high in limits),
    }
