# Independent mathematical and numerical review

Reviewer `p06_quant_closeout` · Implementer `p06_assets` · 2026-12-10. The review concerns the synthetic unit, generation cost and cash-flow references. It uses exact decimal arithmetic and independently chosen boundary probes.

| Calculation | Independent result and reconciliation |
|---|---|
| Incremental generation cost, CAL-06-A | With quantities on a common thermal basis, fuel contributes 36 ÷ 0.6 = 60 EUR per electrical MWh and carbon contributes 0.2 × 75 ÷ 0.6 = 25. Variable O&M contributes 4 directly because it is already stated per electrical MWh. The calculation reproduces 89 EUR/MWh. |
| Time and units | 1,750 kW over 15 minutes supplies 437.5 kWh. A repeated local 02:30 at UTC offsets +02:00 and +01:00 is one elapsed hour. For powers of 4 and 8 MW over 0.25 and 1.25 hours, energy is 11 MWh and the mean power is 11 ÷ 1.5 MW. |
| Price weighting | For prices of −20 and 40 EUR/MWh, time weights of 1 and 0.25 hours yield −8 EUR/MWh. Volume weights of 1 and 2 MWh yield 20 EUR/MWh. A zero total volume is invalid for this statistic. |
| Cash and signs | Purchase of 2 MWh at −20 EUR/MWh earns gross cash of 40 EUR. A 1 EUR fee leaves +39 EUR. A sale of the same volume at that negative price gives −41 EUR after the same fee. An energy-only procurement at prices −20 and 60 for 2 and 0.5 MWh costs −10 EUR. |
| Capacity factor | Zero generation at positive rating and duration yields zero. Nonpositive or nonfinite rating is rejected by the reference tests. Interpret the ratio relative to the chosen rating and comparable measurement period. |

The locked asset/unit/solver test module passed all 20 tests. Direct checks used `uv run --locked --all-groups python -` with decimal arithmetic and relative tolerance `1e-12` plus absolute tolerance `1e-10` for the working magnitudes. [Unit and asset tests](../../tests/test_lab_assets.py) · [Quantities source](../../companion/src/qpt_lab/quantities.py) · [Notation](../../NOTATION.md)

**P06-QUANT-01 · Minor, resolved.** A direct probe with 2 MWh at 1e308 EUR/MWh initially returned infinity. The revised helper rejects the nonfinite interval cost. Two finite 1e308 EUR interval costs also failed with a sum overflow instead of returning a value. The bounded calibration result remained the same.

The calculations establish dimensional and sign correctness within the illustrated boundaries. The commercial quantities are synthetic cash identities. No fees, rule obligations, asset performance or settlement values have been inferred from market data.
