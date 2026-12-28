# Phase 05 independent publication spot check

Reviewer `codex:phase05_finish_publication` · 2026-12-28

I examined the existing [calibration HTML](../../editorial/calibration-samples/_calibration/index.html) and [calibration PDF](../../editorial/calibration-samples/_calibration/qpt-editorial-calibration.pdf). This was a spot check of the rendered files. I did not rebuild the calibration or rerun its code cells.

| Check | Observation |
|---|---|
| HTML structure | Parsed six files and resolved all 277 local links and asset references, including internal anchor targets. The marginal-cost chart carries alternative text that explains the component values and total. |
| PDF structure | PyMuPDF extracted text from all 14 pages with no replacement characters. The file contains 42 link annotations and 15 bookmarks. Its catalog lacks tagging information. |
| PDF layout | Inspected raster views of all 14 pages. The table of contents, chapter hierarchy, equations, chart, table, three listings and bibliography are visible without obvious clipping or overlap. Pages 6 and 13 are sparse after their chapter exercises. |
| Narrow HTML layout | Reviewed the earlier browser measurements and narrow-view capture. At 420 px the industrial constraints equation required a local scroll of up to 191 px. The earlier reviewer confirmed the equation could be scrolled to its end. I did not repeat the live browser interaction. |

PDF SHA-256 `a508dc653d76ff90792246e7ac7358abc075b041a8736203594bcd7c4f3fe660`.

The outputs are suitable for provisional author review. Splitting the last line of the industrial constraints equation would improve narrow-screen reading. The PDF remains untagged, so it cannot establish a tagged-PDF accessibility release standard.
