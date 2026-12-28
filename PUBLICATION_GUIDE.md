# Publication guide

## Source and release boundary

The repository publishes a Quarto book from approved material in the order of the canonical curriculum. The root [book configuration](_quarto.yml) explicitly lists its render inputs and navigation. During Phase 05 it contains the front matter and references. The [calibration project](editorial/calibration-samples/_quarto.yml) builds its own six-page navigation from an introduction, four samples and backmatter. Its generated output belongs in the ignored `_calibration` directory and is intended for editorial inspection. Public deployment, author names and the canonical repository link await author direction. Add the approved names to `book.author` and the verified repository URL to `book.repo-url` before release.

When an approved section becomes eligible for publication, use the [manuscript architecture](MANUSCRIPT_ARCHITECTURE.md) to assemble its chapter without changing the source lesson identifier. Group chapters under named `book.chapters` parts in canonical order, and register the published chapter inputs in `project.render`. Use `book.appendices` for approved appendices. Place the reader glossary in an approved backmatter appendix with entries drawn from the [canonical glossary](GLOSSARY.md). Reserve the final References chapter for cited entries from the [central bibliography](references/references.bib). Keep governance files, source registers, templates, solutions pending a release decision and calibration outside publication inputs. [Quarto book structure](https://quarto.org/docs/books/book-structure.html)

The source uses Pandoc citations and author-date citeproc. Number figures, tables, listings and selected equations with Quarto's identifiers. Use native technical prose, tables and labelled footnotes. Derive displayed numbering from document order and use stable references in links. Use MathJax for HTML and LaTeX mathematics for PDF. [Quarto book cross-references](https://quarto.org/docs/books/book-crossrefs.html) · [Quarto citations](https://quarto.org/docs/authoring/citations.html)

## Build and inspect

Install Quarto and use a Python environment with Jupyter and the `python3` kernel for executable samples. Configure the editor's approved dependencies before running computations. TinyTeX supplies LuaLaTeX for PDF. It can be installed with `quarto install tinytex` without altering the system PATH, or use an available TeX Live installation. Run these commands from the repository root.

For author review of an active lesson, run `python scripts/render_lesson_preview.py` from the locked environment. Pass `--quarto <executable>` when using a portable installation. The command checks the ledger, assembles the active lesson with approved excerpts in canonical order, and builds private HTML under `artifacts/lesson-previews/`. Quarto builds the source as chapters. The preview receipt identifies the lesson fingerprints used for the build. Declare any needed relative file paths in the active lesson's `preview_assets` list, using permitted figures, companion files and teaching fixtures. Inspect the active lesson's chapter as well as the preview index. Keep this preview separate from the public render configuration.

```console
quarto check jupyter
python scripts/validate_all.py
quarto render --to all
quarto render editorial/calibration-samples --to all
```

The book writes into `_book/`. The editorial build writes into `editorial/calibration-samples/_calibration/`. Use the combined render for a publication review and `--to html` for HTML-only checks. A later single-format project render can replace the prior output directory. The [HTML stylesheet](styles/textbook.scss) uses the base Bootstrap theme with Georgia or a local serif fallback for prose, system sans for navigation and headings, and a local monospace stack for code. Quarto compiles the stylesheet into each build. The PDF uses A4 KOMA-Script `scrreprt`, LuaLaTeX's default Latin Modern family and [shared typography settings](styles/textbook.tex) for headings and captions. [Quarto HTML themes](https://quarto.org/docs/output-formats/html-themes.html) · [Quarto PDF engines](https://quarto.org/docs/output-formats/pdf-engine.html)

The release book retains `freeze: auto` for routine builds. A release validation should force a fresh execution with `--execute` and inspect results against committed inputs. The calibration project disables freezing and cache. It treats execution errors as failures. Keep sample and lesson code deterministic, bounded and offline. Leave network-dependent research or full experiments in governed companion tooling. [Quarto execution options](https://quarto.org/docs/computations/execution-options.html)

## Editorial verification

1. Inspect the built HTML on a wide and narrow viewport. Follow chapter and object links, exercise anchors, citation links, footnotes and browser navigation. Check search, headings, mathematical rendering and code overflow. Verify image alt text in the rendered DOM. Check focus indicators and distinguish meaning in monochrome.
2. Open PDF output page by page. Check typography, hierarchy, equations and alignment, figure and table placement, page breaks, literate code, citation resolution and readable bibliography. Use searchable PDF text and link annotations as additional checks. Review PDF accessibility for the chosen engine and record what the artifact preserves.
3. Record commands, versions, outcomes, defects and inspected pages in the review. Document missing tools and format limitations. Follow the [figure](FIGURE_STYLE_GUIDE.md) and [table](TABLE_STYLE_GUIDE.md) standards for corrections before release.
