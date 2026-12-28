# Independent publication review · P01.C01.L01

| Record | Value |
|---|---|
| Reviewer and date | `p08_publication` · 2026-12-11 |
| Role and verdict | `publication` · **Pass** |
| Writer | `codex-editor`. The reviewer did not draft or revise the lesson. |
| Reviewed manuscript | `manuscript/chapters/p01-c01-l01-power-energy-and-units.qmd` |
| Final manuscript SHA-256, UTF-8 with LF normalization | `412e2119532615b4a699651622ef3272d46f662405b201a70e13a2818bb67470` |
| Preview | [Final chapter](../../../artifacts/lesson-previews/p01-c01-l01-a3vpx13g/_preview/manuscript/chapters/preview-p01-c01.html) · [Source fingerprint receipt](../../../artifacts/lesson-previews/p01-c01-l01-a3vpx13g/preview-sources.json) |
| Rendered HTML file SHA-256 | `dfeeb46249b170f0ea0604225d3d52127b0136abd5cb73f540ed1a0dd235eec2` |

## Checks on the submitted revision

- Chromium 158.0.8127.108 displayed the private chapter at 1,440 × 960 and 420 × 900. Each viewport loaded the chapter, its single authorized lesson, 18 MathJax expressions, the three data rows, the SVG illustration and the three exercises. Heading hierarchy and visible labels identify the lesson as 1.1 and the figure, equation and listing each as 1.1 within its own reference type.
- The equation, figure and listing links resolve within the chapter, with zero unresolved Quarto references and zero broken local anchors in the lesson body. The three bibliography links resolve to the BIPM, Bundesnetzagentur and National Grid Electricity Distribution entries on the References page.
- The chart loads with descriptive alternative text and a visible caption. Its two shaded rectangles, dashed baseline and quantity labels remain distinguishable without relying on color. The linked figure and Python companion match the repository source assets byte for byte.
- Listing 1.1 contains the exact NumPy demonstration and the executed output. It displays `By interval: [1.0, 0.5] MWh` and `Combined: 1.50 MWh`. [Browser DOM measurements](../../../artifacts/review-p08-publication/browser-output.json)

## Findings and closure

| ID | Severity | Initial issue and final recheck |
|---|---|---|
| PUB-01 | Major | Initial preview `p01-c01-l01-eb_meuo7`, Listing 1.1. The tilde fence left the listing as prose, with an unresolved reference and no output in the reader artifact. The corrected executable fence produces `data-execution_count="1"`, the numbered listing target and both expected lines in the final HTML. **Resolved.** |
| PUB-02 | Minor | Initial preview, “From rate to amount”. At 420 pixels the long MathJax conversion extended past the right edge. Separating the time conversion from multiplication and shortening the numbered display kept all mathematics within both tested viewports. **Resolved.** |

The narrow preview can require a horizontal scroll inside the code pane for the assertion line. Chart annotations shrink with the SVG at that width, and the caption, alt text and adjacent arithmetic retain the quantities. The page itself has no horizontal overflow. This review covers the current local HTML preview. PDF output, print layout and an offline MathJax configuration were outside its scope.
