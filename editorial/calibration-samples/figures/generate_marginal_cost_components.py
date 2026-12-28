"""Reproduce the figure for the illustrative CCGT cost calculation."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt


def main() -> None:
    source = Path(__file__).resolve()
    styles = source.parents[3] / "styles"
    colors = json.loads((styles / "semantic-colors.yaml").read_text(encoding="utf-8"))["colors"]
    plt.style.use(styles / "textbook.mplstyle")

    incremental_efficiency = 0.60
    fuel_eur_per_thermal_mwh = 36
    carbon_eur_per_tonne = 75
    emissions_tonnes_per_thermal_mwh = 0.20
    maintenance_eur_per_electrical_mwh = 4
    costs = [
        fuel_eur_per_thermal_mwh / incremental_efficiency,
        carbon_eur_per_tonne * emissions_tonnes_per_thermal_mwh / incremental_efficiency,
        maintenance_eur_per_electrical_mwh,
    ]

    figure, axes = plt.subplots(figsize=(6.1, 2.45), layout="constrained")
    axes.barh(["Fuel", "Carbon", "Variable maintenance"], costs, color=colors["conventional_generation"])
    for row, cost in enumerate(costs):
        axes.text(cost + 1.1, row, f"{cost:.0f}", va="center")
    axes.invert_yaxis()
    axes.set(xlim=(0, 68), xticks=range(0, 61, 10), xlabel="Cost contribution (EUR per electrical MWh)")
    axes.grid(False, axis="y")
    axes.grid(True, axis="x")
    axes.tick_params(axis="y", length=0)
    figure.savefig(source.with_name("marginal-cost-components.png"))
    plt.close(figure)


if __name__ == "__main__":
    main()
