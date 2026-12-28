# Independent publication design check

Reviewer `p05_sample_review` · 2026-12-02. The publication configuration and styles were authored by `p05_publication`. I reviewed the HTML output and design. The publication author recorded the separate PDF render and page checks. [Publication rendering review](publication-rendering-review.md)

## What I checked

| Area | Observed result |
|---|---|
| Output separation | Root `_book/index.html` and `_book/references.html` are the only root pages. Root navigation and the search index exclude the calibration samples. The preview has its own six HTML pages. Git ignores both output directories. |
| Reproducibility | Quarto 1.11.9 rendered the root and preview to HTML from a separate local copy of the two project configurations, source pages, figure assets, styles and bibliography. The Jupyter log shows execution of the three named Python listings. The root and preview output checks also pass on repository renders. |
| Chapters and numbered objects | The calibration front and back matter are unnumbered. The four samples are numbered 1–4. The internal section, equation, figure, table and listing anchors resolve, including Equation 1.1, Figure 1.1, Table 1.1 and Listings 2.1, 3.1 and 4.1. |
| Citations and links | Each HTML build passed 277 local link and asset checks in the preview, including 14 Quarto cross-reference occurrences. Five author–year citations point to their entries in the preview bibliography. |
| Figures | Figure 1.1 uses the expected PNG. Its rendered image element contains the descriptive alternative text with the value and unit of each bar. |
| Executed outputs | Forecasts [54, 55, 59], signed errors [8, −7, 0] and MAE 5.0 EUR/MWh appear in the forecasting chapter. Battery output gives 0.50, 1.45 and 0.50 MWh and gross cash of 32.20 EUR. Industrial output gives costs of 112.00 and 82.00 EUR, a 30.00 EUR difference. |
| Readability | Inspected the publication reviewer's 1440 px and 420 px captures. The wide market view shows the multiline equation and its number without the scrollbar visible in the first render. The narrow market and forecasting views retain readable prose, labels, cross-reference links and page navigation. |
| Contrast | Calculated the four shared foreground contrast ratios against white and the tinted code background from the SCSS values. The respective ranges are 6.39–14.29:1 and 5.94–13.27:1. This covers the named prose, heading, link and caption colors. [W3C contrast calculation guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) |
| Execution settings | The preview disables freezing and cache and sets `error: false`. The main project uses `freeze: auto` for routine builds, and the publication guide calls for `--execute` at release validation. |

The HTML pages use an external MathJax library for display. Independent checks of links, text and generated outputs cover the listed fixtures and do not establish offline mathematics or full accessibility conformance.

## Finding and disposition

P05-PUB-IND-01 · Minor. Citeproc emitted plural author groups for Sioshansi et al. and Hyndman and Athanasopoulos while the source predicates were singular. The revised Qmd predicates agree with the rendered author groups. The links and bibliography entries already resolved in the inspected builds.

**Disposition.** HTML design and the draft publication separation are suitable for provisional calibration. The final PDF listing and page inspection are in the publication rendering review.
