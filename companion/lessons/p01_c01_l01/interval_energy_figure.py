"""Reproduce the two-quarter energy illustration in P01.C01.L01."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

from matplotlib import pyplot as plt

from qpt_lab.quantities import power_to_energy


ROOT = Path(__file__).resolve().parents[3]
OUTPUT = ROOT / "manuscript" / "figures" / "p01-c01-l01-interval-energy.svg"


def main() -> None:
    colors = json.loads((ROOT / "styles/semantic-colors.yaml").read_text(encoding="utf-8"))["colors"]
    quarter_hours = 0.25
    with plt.style.context(ROOT / "styles/textbook.mplstyle"), plt.rc_context(
        {"svg.hashsalt": "qpt-p01-c01-l01"}
    ):
        figure, axis = plt.subplots(figsize=(7.1, 3.2), layout="constrained")
        for start, average_mw in ((0.0, 4.0), (0.25, 2.0)):
            amount = power_to_energy(average_mw, quarter_hours)
            axis.bar(start, average_mw, width=quarter_hours, align="edge",
                     color=colors["observed_price"], edgecolor="#193a5a", alpha=0.25)
            axis.text(start + quarter_hours / 2, average_mw / 2,
                      f"{average_mw:g} MW mean\n{amount:g} MWh", ha="center", va="center")
        axis.hlines(4.0, 0, 0.5, color="#193a5a", linestyle="--")
        axis.text(0.5, 4.13, "Initial assumption: 4 MW throughout",
                  ha="right", va="bottom", fontsize=9)
        axis.set(xlabel="Elapsed time (h)", ylabel="Equivalent mean power (MW)",
                 xlim=(-0.012, 0.512), ylim=(0, 5), xticks=[0, 0.25, 0.5], yticks=[0, 2, 4])
        axis.set_xticklabels(["0", "0.25", "0.50"])
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(OUTPUT, metadata={"Date": None})
        plt.close(figure)


if __name__ == "__main__":
    main()
