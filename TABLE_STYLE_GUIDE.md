# Table style guide

Use a table when the reader must compare exact quantities, record a compact set of assumptions or inspect inputs and calculations. Use a clear caption and include scope beside the table. Use `tbl-<lesson-id-lower-hyphen>-<slug>` in an authorized lesson and `tbl-cal-<slug>` in calibration. Refer to it with a Quarto cross-reference so numbering adapts to both formats. [Quarto table documentation](https://quarto.org/docs/authoring/tables.html)

## Structure and precision

- Give each column a single meaning, a clear short heading and units where applicable. Name currency and basis when values could otherwise be read as cash, power prices or energy prices.
- Align numeric columns to the right, and use consistent, defensible precision by column. State rounding rules if they affect the conclusion. Explain abbreviations and define missing values explicitly, such as “Not measured” or “Unavailable”. Use zero when it is a value.
- Report observation period, market or asset scope, sample size and aggregation where applicable. Label illustrative or modeled values directly. Place provenance, source version, study locator, or reproducible script in the caption or an adjacent note.
- Prefer one header row. Use scoped headers and a text alternative if complex structure requires grouped columns. Split wide tables into related tables or move detail into a companion artifact. Check the smallest HTML viewport and printed PDF width. A caption and headings should remain intelligible when the table moves to another page.

## Comparisons

For model comparisons identify the forecast task, market area, held-out period, horizon, baseline, information set and evaluation metric. Units, uncertainty and economic scores belong beside their estimates when relevant. Compare significance or practical differences on matched tasks before interpreting rankings.

For battery results keep gross market proceeds, charging purchases, fees, degradation charges, imbalance, net proceeds and risk measures separate where relevant. Identify simulated, metered and settled quantities. For industrial results keep energy procurement, peak demand and other tariff components separate. Identify the service level, applicable flexibility constraints and whether production feasibility is modeled or validated.

```markdown
| Quantity | Value (MWh) |
|:---------|------------:|
| Illustrative quantity | 1.00 |

: Caption with scope. {#tbl-p01-c01-l01-slug}
```

Discuss the comparison or limitation the reader should take from the table. The prose can leave the individual cells to the reader.
