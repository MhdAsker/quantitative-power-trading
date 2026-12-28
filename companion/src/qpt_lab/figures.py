"""Representative price forecast plot using the existing publication style."""

import json
from pathlib import Path


def forecast_figure(root: Path, result: dict, output: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    colors = json.loads((root / "styles/semantic-colors.yaml").read_text(encoding="utf-8"))["colors"]
    slots = [slot[11:16] for slot in result["delivery_start_utc"]]
    with plt.style.context(root / "styles/textbook.mplstyle"), matplotlib.rc_context({"svg.hashsalt": "qpt-phase06"}):
        figure, axis = plt.subplots(layout="constrained")
        try:
            axis.plot(slots, result["observed_price_eur_per_mwh"], marker="o",
                      color=colors["observed_price"], label="Synthetic realization")
            axis.plot(slots, result["forecast_price_eur_per_mwh"], marker="s", linestyle="--",
                      color=colors["forecast_price"], label="Weekly baseline")
            axis.set(xlabel="Delivery start (UTC)", ylabel="Illustrative price (EUR/MWh)",
                     title="Synthetic weekly persistence calibration")
            axis.legend()
            for suffix in ("svg", "png"):
                metadata = {"Date": None} if suffix == "svg" else None
                figure.savefig(output / f"phase06-forecast.{suffix}", metadata=metadata)
        finally:
            plt.close(figure)
