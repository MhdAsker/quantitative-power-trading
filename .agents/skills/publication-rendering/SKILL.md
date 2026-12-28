---
name: publication-rendering
description: Render and inspect an authorized lesson preview, a calibration preview or the Quarto book.
---

# Publication Rendering

**Inputs.** Target output, Quarto toolchain, Jupyter dependencies for samples and a PDF engine when requested.

**Context.** PUBLICATION_GUIDE.md, FIGURE_STYLE_GUIDE.md, TABLE_STYLE_GUIDE.md and _quarto.yml.

**Procedure.** Check book routing. For an active lesson, run `python scripts/render_lesson_preview.py` and inspect its private chapter. For book and calibration builds, use the commands in PUBLICATION_GUIDE.md. Inspect references, numbering, code output and assets. Test HTML behavior and PDF pagination or report the exact missing dependency.

**Output and quality.** Reviewed artifacts or reproducible diagnostics with command and versions. Keep calibration renders disjoint and verify the actual artifact for each claimed format.

**Scope and completion.** Follow the section and calibration boundaries in AGENTS.md. Report unverifiable targets with causes and retry within scope. Complete when requested targets render and checks are recorded, or a specific blocker is recorded.
