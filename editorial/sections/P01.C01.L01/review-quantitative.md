# Independent domain, mathematics and computation review

| Field | Record |
|---|---|
| Lesson | P01.C01.L01 · Power, energy and units |
| Reviewed manuscript | `manuscript/chapters/p01-c01-l01-power-energy-and-units.qmd` |
| Normalized SHA-256 | `30b395155053128912d4ddc048a9d01a857611b864b7c6e43de2847a1e9efb5e` |
| Stage and date | Initial independent review · 2026-12-11 |
| Reviewer | `p08_math` |
| Independence | Recomputed quantities and ran the exact listing. Made no edits to the manuscript, companion code or ledger. |

| Role | Checks | Verdict |
|---|---|---|
| `domain` | Physical boundary and injection-positive convention, distinction between instantaneous, rated and average power, conditional diagnosis of inconsistent signed records, and limits of an interval mean for instantaneous feasibility. The application explains comparison conditions without asserting a governing market rule. | Pass with minor wording finding MATH-01 |
| `mathematics_statistics` | `eq-p01-c01-l01-interval-energy` follows exactly from the constant-equivalent mean definition when duration is positive. Elapsed-time conversion, sum over disjoint intervals, weighting unequal durations, signed withdrawal and power-limit counterexample reconcile. No statistical modeling asserted. | Pass with minor wording finding MATH-01 |
| `computational` | Executed the authoritative, extracted Python listing with the locked interpreter and checked it against independent rational arithmetic and `qpt_lab.quantities`. Inspected the figure source and generated SVG for consistency of quantities, width, heights, units and initial scenario label. | Pass |

## Independent numerical evidence

The first quarter transfers $4(15/60)=1$ MWh. The half-hour amount of 500 kWh implies $0.5/0.5=1$ MW. To yield that net energy at the same connection after the first quarter, the signed second-quarter energy must be $0.5-1=-0.5$ MWh and the mean must be $-0.5/(15/60)=-2$ MW. The half-hour estimate is $4(30/60)=2$ MWh and the revision gives $4/4+2/4=1.5$ MWh, or 3 MW across the half-hour. At 2 MW and 6 MW for one-eighth of an hour each, the total is again 1 MWh, although 6 MW exceeds the stipulated 5 MW limit.

The unequal-duration exercise yields $0.5+2+4.5=7$ MWh and a full-period mean of $14/3$ MW, contrasting with the simple arithmetic mean of 4 MW and the sum of 12 MW. In the zero-net exercise, equal opposite transfers during equal subintervals cancel. A positive duration with a zero mean gives zero net energy. The companion rejects zero elapsed duration.

I ran `uv run --locked --all-groups python -` with a local review script that selected `lst-p01-c01-l01-interval-energy` using `manuscript_source.parts`, checked the manuscript digest and executed that listing in a child process with the same Python interpreter. Its stdout was:

```text
By interval: [1.0, 0.5] MWh
Combined: 1.50 MWh
```

Independent checks used `fractions.Fraction` and reconciled `power_to_energy`, `aggregate_energy_mwh` and `average_power_mw` to the inputs and expected units. The generated SVG has two quarter-hour widths and correctly positioned 4 and 2 MW bars with 1 and 0.5 MWh labels.

| ID | Lesson and location | Severity | Evidence and correction |
|---|---|---|---|
| MATH-01 | P01.C01.L01 · “A half-hour estimate and its update”, first and third paragraphs and dashed figure reference | minor | The sentence states only a 4 MW half-hour mean. That specifies the 2 MWh baseline total, while assigning the change to the second quarter presupposes a 4 MW first-quarter baseline. The figure itself labels its initial line “4 MW throughout”. State the illustrative baseline assumes constant 4 MW throughout both quarters to align narrative, figure and interval attribution. |

No blocker or major finding in the assigned scopes. Publication and citation-passage rechecks are separate reviews.
