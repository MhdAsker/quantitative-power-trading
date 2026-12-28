"""Deterministic illustrative inputs for the provisional laboratory."""

from datetime import datetime, timedelta

from .energy_data import EnergyRecord, parse_utc


PRICE_DATASET_ID = "DS-601"
PRICE_SOURCE_ID = "SRC-SYN-PRICE"


def price_fixture(settings: dict) -> tuple[list[EnergyRecord], list[EnergyRecord], datetime]:
    """Create one previous weekly slot per target, a late revision and observed outcomes."""
    origin = parse_utc(settings["forecast_origin_utc"])
    target_start = parse_utc(settings["target_start_utc"])
    duration = timedelta(hours=1)
    weekly_lag = timedelta(hours=settings["lag_hours"])
    previous, actual = [], []

    def observation(start, value, revision="r0", publication_delay=5):
        end = start + duration
        publication = end + timedelta(minutes=publication_delay)
        return EnergyRecord(
            dataset_id=PRICE_DATASET_ID,
            source_id=PRICE_SOURCE_ID,
            bidding_zone=settings["bidding_zone"],
            market=settings["market"],
            product=settings["product"],
            market_rule_version=settings["market_rule_version"],
            delivery_start_utc=start,
            delivery_end_utc=end,
            observed_at_utc=end,
            published_at_utc=publication,
            available_at_utc=publication + timedelta(minutes=5),
            retrieved_at_utc=publication + timedelta(hours=1),
            variable="price",
            value=value,
            unit="EUR/MWh",
            kind="observation",
            revision_id=revision,
        )

    for offset, (prior_price, target_price) in enumerate(zip(
        settings["prior_price_eur_per_mwh"], settings["observed_price_eur_per_mwh"], strict=True
    )):
        start = target_start + offset * duration
        previous.append(observation(start - weekly_lag, prior_price))
        actual.append(observation(start, target_price))
    revised_start = previous[1].delivery_start_utc
    revised_publication = origin + timedelta(minutes=20)
    delay_minutes = (revised_publication - revised_start - duration) / timedelta(minutes=1)
    previous.append(observation(revised_start, settings["late_revision_price_eur_per_mwh"], "r1", delay_minutes))
    return previous, actual, origin
