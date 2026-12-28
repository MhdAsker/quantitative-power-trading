"""Small point-in-time selection and chronological evaluation references."""

from dataclasses import dataclass, fields, replace
from datetime import datetime, timedelta
from math import hypot, isfinite, sqrt
from statistics import fmean
from typing import Iterable, Literal, Sequence

from .energy_data import EnergyRecord, parse_utc


class UnavailableFeature(LookupError):
    """No unambiguous record qualifies at the decision origin."""


@dataclass(frozen=True)
class FeatureRequest:
    """Exact delivery, provenance, semantics and unit requested at an origin."""

    dataset_id: str
    source_id: str
    bidding_zone: str
    market: str
    product: str
    market_rule_version: str
    delivery_start_utc: datetime
    delivery_end_utc: datetime
    variable: str
    unit: str
    kind: str = "observation"
    member_id: str | None = None

    def __post_init__(self) -> None:
        start = parse_utc(self.delivery_start_utc)
        end = parse_utc(self.delivery_end_utc)
        if end <= start:
            raise ValueError("a feature request needs a positive delivery duration")
        object.__setattr__(self, "delivery_start_utc", start)
        object.__setattr__(self, "delivery_end_utc", end)

    @classmethod
    def from_record(cls, record: EnergyRecord) -> "FeatureRequest":
        return cls(**{field.name: getattr(record, field.name) for field in fields(cls)})

    def shifted(self, delta: timedelta) -> "FeatureRequest":
        return replace(
            self,
            delivery_start_utc=self.delivery_start_utc + delta,
            delivery_end_utc=self.delivery_end_utc + delta,
        )


def _clock_eligible(record: EnergyRecord, cutoff: datetime) -> bool:
    published, available = record.published_at_utc, record.available_at_utc
    if published is None or available is None:
        return False
    if published > cutoff or available > cutoff:
        return False
    if record.kind == "operational_forecast":
        return record.issued_at_utc is not None and record.issued_at_utc <= cutoff
    if record.kind == "observation":
        # A prior slot in the same still-uncleared auction is not available history.
        return (
            record.observed_at_utc is not None
            and max(record.observed_at_utc, record.delivery_end_utc) <= cutoff
        )
    return False


def _revision_order(record: EnergyRecord) -> tuple[datetime, datetime, datetime]:
    # Called only for eligible rows with independently recorded publication and receipt.
    published, available = record.published_at_utc, record.available_at_utc
    assert published is not None and available is not None
    return record.issued_at_utc or published, published, available


def select_feature(
    rows: Iterable[EnergyRecord],
    request: FeatureRequest,
    origin: datetime,
    deadline: datetime | None = None,
) -> EnergyRecord:
    """Select the latest eligible vintage of one exact requested series interval."""

    cutoff = parse_utc(origin)
    if deadline is not None and cutoff > parse_utc(deadline):
        raise ValueError("forecast origin is after the decision deadline")
    if request.kind not in {"observation", "operational_forecast"}:
        raise ValueError("an operational feature requires observation or operational forecast semantics")
    eligible = [
        row for row in rows
        if FeatureRequest.from_record(row) == request and _clock_eligible(row, cutoff)
    ]
    if not eligible:
        raise UnavailableFeature(f"no eligible {request.variable} record at {cutoff.isoformat()}")
    best_rank = max(map(_revision_order, eligible))
    latest = [row for row in eligible if _revision_order(row) == best_rank]
    if len(latest) != 1:
        raise UnavailableFeature("ambiguous latest vintage. Resolve duplicates or revision ordering")
    chosen = latest[0]
    if chosen.quality_flag != "valid" or chosen.value is None:
        raise UnavailableFeature("latest eligible vintage is missing or fails the quality policy")
    return chosen


def seasonal_persistence(
    rows: Iterable[EnergyRecord],
    target_requests: Sequence[FeatureRequest],
    origin: datetime,
    *,
    lag: timedelta = timedelta(days=7),
    deadline: datetime | None = None,
) -> tuple[float, ...]:
    """Use exactly one elapsed lag for every forecast target, or fail explicitly."""

    cutoff = parse_utc(origin)
    if lag <= timedelta(0) or not target_requests:
        raise ValueError("a seasonal baseline requires a positive lag and at least one target")
    if any(target.kind != "observation" or target.delivery_start_utc < cutoff
           for target in target_requests):
        raise ValueError("baseline targets must describe observations of future delivery")
    frozen_rows = tuple(rows)
    return tuple(
        select_feature(frozen_rows, target.shifted(-lag), cutoff, deadline).value
        for target in target_requests
    )


def rolling_history_mean(
    rows: Iterable[EnergyRecord],
    reference: FeatureRequest,
    origin: datetime,
    *,
    periods: int,
    deadline: datetime | None = None,
) -> float:
    """Average contiguous observations immediately before the reference interval."""

    if periods < 1 or reference.kind != "observation":
        raise ValueError("rolling mean requires a positive observation window")
    duration = reference.delivery_end_utc - reference.delivery_start_utc
    frozen_rows = tuple(rows)
    return fmean(
        select_feature(frozen_rows, reference.shifted(-i * duration), origin, deadline).value
        for i in range(1, periods + 1)
    )


@dataclass(frozen=True)
class TimeWindow:
    """Half-open delivery time window."""

    start_utc: datetime
    end_utc: datetime

    def __post_init__(self) -> None:
        start, end = parse_utc(self.start_utc), parse_utc(self.end_utc)
        if start >= end:
            raise ValueError("window start must precede its end")
        object.__setattr__(self, "start_utc", start)
        object.__setattr__(self, "end_utc", end)

    def contains(self, start: datetime, end: datetime) -> bool:
        return self.start_utc <= parse_utc(start) < parse_utc(end) <= self.end_utc


@dataclass(frozen=True)
class ChronologicalSplit:
    """Ordered, non-overlapping initial fit, tuning and holdout deliveries."""

    training: TimeWindow
    validation: TimeWindow
    test: TimeWindow

    def __post_init__(self) -> None:
        if self.training.end_utc > self.validation.start_utc or self.validation.end_utc > self.test.start_utc:
            raise ValueError("training, validation and test must be chronological and disjoint")


@dataclass(frozen=True)
class ForecastFold:
    training_windows: tuple[TimeWindow, ...]
    evaluation_window: TimeWindow
    forecast_origin_utc: datetime
    fit_cutoff_utc: datetime
    stage: Literal["validation", "test"]

    def __post_init__(self) -> None:
        origin = parse_utc(self.forecast_origin_utc)
        fit = parse_utc(self.fit_cutoff_utc)
        windows = tuple(self.training_windows)
        if not windows or any(a.end_utc > b.start_utc for a, b in zip(windows, windows[1:])):
            raise ValueError("training windows must be ordered and disjoint")
        if windows[-1].end_utc > fit or fit > origin or self.evaluation_window.start_utc < origin:
            raise ValueError("training and fit clocks must precede evaluation")
        if self.stage not in {"validation", "test"}:
            raise ValueError("stage must be validation or test")
        object.__setattr__(self, "training_windows", windows)
        object.__setattr__(self, "forecast_origin_utc", origin)
        object.__setattr__(self, "fit_cutoff_utc", fit)

def rolling_folds(
    split: ChronologicalSplit,
    origins: Iterable[datetime],
    horizon: timedelta,
    *,
    stage: Literal["validation", "test"] = "validation",
    lead: timedelta = timedelta(0),
    lookback: timedelta | None = None,
    gap: timedelta = timedelta(0),
) -> tuple[ForecastFold, ...]:
    """Build expanding or sliding folds. Final test fit freezes before holdout."""

    if horizon <= timedelta(0) or (lookback is not None and lookback <= timedelta(0)):
        raise ValueError("horizon and lookback must be positive")
    if gap < timedelta(0) or lead < timedelta(0):
        raise ValueError("lead and gap must be nonnegative")
    if stage not in {"validation", "test"}:
        raise ValueError("stage must be validation or test")
    evaluation_bounds = split.validation if stage == "validation" else split.test
    fold_origins = tuple(map(parse_utc, origins))
    if not fold_origins or any(a >= b for a, b in zip(fold_origins, fold_origins[1:])):
        raise ValueError("provide strictly increasing forecast origins")
    final_fit = min(fold_origins[0], split.test.start_utc)
    folds = []
    for origin in fold_origins:
        start = origin + lead
        end = start + horizon
        if not evaluation_bounds.contains(start, end):
            raise ValueError(f"{stage} forecast horizon crosses the declared evaluation boundary")
        fit = origin if stage == "validation" else final_fit
        train_end = fit - gap
        train_start = split.training.start_utc if lookback is None else train_end - lookback
        windows = []
        for part in (split.training, split.validation):
            left = max(train_start, part.start_utc)
            right = min(train_end, part.end_utc)
            if left < right:
                windows.append(TimeWindow(left, right))
        if not windows:
            raise ValueError("no training data remain after restricting the training window")
        folds.append(ForecastFold(tuple(windows), TimeWindow(start, end), origin, fit, stage))
    return tuple(folds)


def training_labels(
    rows: Iterable[EnergyRecord],
    requests: Sequence[FeatureRequest],
    fold: ForecastFold,
) -> tuple[EnergyRecord, ...]:
    """Select mature observation labels at the fit cutoff, preserving request order."""

    frozen_rows = tuple(rows)
    for request in requests:
        if request.kind != "observation" or not any(
            window.contains(request.delivery_start_utc, request.delivery_end_utc)
            for window in fold.training_windows
        ):
            raise ValueError("training labels must be observations in the declared fit windows")
    return tuple(select_feature(frozen_rows, request, fold.fit_cutoff_utc) for request in requests)


def _finite_pairs(
    realized: Sequence[float], predicted: Sequence[float],
) -> tuple[tuple[float, float], ...]:
    if len(realized) != len(predicted) or not len(realized):
        raise ValueError("scores require nonempty, equal-length paired inputs")
    pairs = tuple(zip(realized, predicted, strict=True))
    if not all(isfinite(a) and isfinite(b) for a, b in pairs):
        raise ValueError("scores require finite inputs and an explicit common coverage mask")
    return pairs


def point_scores(
    realized: Sequence[float],
    predicted: Sequence[float],
    *,
    benchmark: Sequence[float] | None = None,
) -> dict[str, float]:
    """Return MAE, RMSE and observed-minus-predicted bias in target units."""

    errors = tuple(a - b for a, b in _finite_pairs(realized, predicted))
    mae = fmean(map(abs, errors))
    scores = {"mae": mae, "rmse": hypot(*errors) / sqrt(len(errors)), "bias": fmean(errors)}
    if benchmark is not None:
        baseline_mae = fmean(abs(a - b) for a, b in _finite_pairs(realized, benchmark))
        if baseline_mae == 0:
            raise ValueError("relative MAE is undefined for a zero benchmark MAE")
        scores["relative_mae"] = mae / baseline_mae
    return scores
