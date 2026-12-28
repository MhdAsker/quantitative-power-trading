# Phase 05 publication rendering review

Initial publication build and visual checks `p05_publication` · Independent HTML review `p05_sample_review` · Closeout rerender and PDF review `root` · 2026-12-07.

## Reproducible commands

Run from the repository root with Quarto, LuaLaTeX and a Jupyter Python kernel. The closeout used Quarto 1.11.9, LuaHBTeX 1.24.0 and Python 3.12. The reference build used local synthetic inputs.

```console
quarto render --to all
quarto render editorial/calibration-samples --to all
python scripts/validate_all.py
python -m unittest discover -s tests -q
```

The root book and calibration preview use separate configurations and output directories. Both contain navigation and references. Only the preview contains the four calibration chapters and runs their three code listings. Keep the preview in editorial review. See the [publication guide](../../PUBLICATION_GUIDE.md) and [independent HTML checks](publication-independent-check.md).

## Final inspected results

| Output | Observed result |
|---|---|
| Main book HTML | Two HTML pages and 49 local links and assets checked. The search index excludes calibration. |
| Calibration HTML | Six HTML pages and 277 local links and assets checked. Chart alt text, three executed outputs and five bibliography entries are present. |
| Main book PDF | Four A4 pages checked visually, including the cover, contents, front matter and references. |
| Calibration PDF | Fourteen A4 pages checked visually. Equation, table, figure and listing numbers resolve. All three printed code results and five references match the source build. The forecasting and battery exercises fit on their respective listing or discussion pages, and the industrial listing precedes its interpretation. |

Both combined builds exited successfully. The PDF checks used page rasterizations at 110 dpi, text extraction and navigation annotations. The calibration preview has three numbered listings and an unnumbered bibliography. The final reference formatting reflects all four journal articles' verified volume and page or article numbers.

## Findings and corrections

| Finding | Disposition |
|---|---|
| Shared CSS path resolved incorrectly from the nested project. | Both projects now compile the same SCSS theme. |
| Visually suppressed front matter still consumed a chapter number. | Use unnumbered headings for front and back matter. Samples are numbered 1–4. |
| Long Python lines extended beyond the PDF text area. | Wrap listings and use a readable smaller monospaced size through the shared TeX header. |
| A code float could appear after its interpretation and a paragraph could spill onto the next page. | Keep code listings in source order. The shared style also controls widows and orphans. Both PDF projects use 20 mm top and 22 mm bottom margins at 11 pt. |
| Formatted citations had verb agreement errors. Four final journal articles displayed as ahead of print because volume and page details were embedded in the journal field. | Corrected the prose and moved the verified article details into distinct BibTeX fields. Citation keys and publication identities are preserved. |

The HTML preview uses an external MathJax library for display. The PDFs are searchable and include navigation links where applicable. These LuaLaTeX builds are untagged. PDF tagging and accessibility conformance remain release decisions. Sources for the implementation are the [Quarto book cross-reference guide](https://quarto.org/docs/books/book-crossrefs.html) and [Quarto PDF options](https://quarto.org/docs/reference/formats/pdf.html).
