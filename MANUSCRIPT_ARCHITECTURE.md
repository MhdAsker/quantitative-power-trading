# Manuscript architecture

The curriculum supplies editorial identities, titles, parentage and lesson order. The publication build supplies display numbering. Phase 05 uses candidate `1.0.0-rc.1` for planning. Sections enter manuscript production through the single active lesson in [PROGRESS.yaml](PROGRESS.yaml) after the author approves the curriculum. Read the [constitution](AGENTS.md), [charter](BOOK_CHARTER.md) and [publication guide](PUBLICATION_GUIDE.md).

## Hierarchy and identifiers

| Level | Canonical identity or rendered element |
|---|---|
| Book | Quarto book title, front matter and navigation in `_quarto.yml`. |
| Part | `Pnn`, mapped to Quarto's part group in curriculum order. |
| Chapter | `Pnn.Cnn`, one Quarto chapter wrapper. Its document title supplies the H1. |
| Lesson | `Pnn.Cnn.Lnn`, one editorial source in `manuscript/chapters/`. Its first body heading is H2 with `#sec-pnn-cnn-lnn`. |
| Subsection and paragraph | H3 beneath a lesson, H4 when needed, and ordinary prose. Explicit subsection anchors use `sec-pnn-cnn-lnn-<slug>`. |
| Definition, worked example, exercise, research discussion | An in-flow paragraph, heading or a purposeful callout with an optional stable anchor. Use `def-`, `exm-`, `exr-` or `note-` followed by the lesson slug and a short content slug. Generic callout anchors use Markdown links. |
| Equation, figure, table, code listing | `eq-`, `fig-`, `tbl-`, `lst-` followed by the lesson slug and a short content slug. Refer with Quarto's `@` cross-reference syntax. |

Use the same uppercase dotted curriculum ID in the plan, source metadata, review and progress ledger. The lowercase hyphen form is for cross-reference anchors. Pick a descriptive source file suffix and retain it across minor retitles. The book never depends on manually written figure, table, lesson or equation numbers. [Canonical curriculum](CURRICULUM.yaml) · [Quarto book cross-references](https://quarto.org/docs/books/book-crossrefs.html)

## Chapter construction

Use the chapter template to plan a central problem and measurable competencies. The opening explains why the problem arises and identifies the starting knowledge. The chapter develops the approved lesson sequence towards a competency the reader can demonstrate. Place research with the argument it supports. A synthesis connects the mechanism to its practical implications and a small set of exercises tests combined skills. Further reading should be selective and state what the reader will gain from each source.

The wrapper owns the title and structural navigation. Put substantive openings, synthesis, research and exercises in the relevant authorized lesson, or seek a separate editorial scope decision for bridge prose. For an approved edition, assemble each chapter from the approved lesson bodies in curriculum order. Remove the lesson YAML front matter at assembly and retain the canonical H2 anchor and nested headings. Keep input source files and compiled chapter inputs distinct. A raw Quarto include of a lesson file would import its metadata. Resolve assets and references consistently from the assembled chapter and validate the assembled outputs in both formats. Register chapter wrappers in `book.chapters` under their part. The pilot publication can use standalone editorial samples and the public front matter while no lesson is authorized. [Chapter template](templates/chapter-template.qmd) · [Lesson template](templates/lesson-template.qmd) · [Quarto includes](https://quarto.org/docs/authoring/includes.html)

## Lesson metadata and continuity

Supply `title`, `lesson-id`, `chapter-id` and `lesson-anchor` in YAML. When fixtures appear, set `data-basis` to `illustrative` or `empirical` for the main demonstration and mark each dataset locally if the lesson uses both. Use the canonical lesson title on the H2 anchor. Stable labels remain unique across assembled chapters. Use the existing editorial directory for the plan, evidence, reviews, corrections and handoff. The final approval event records the approved `manuscript` path and `manuscript_sha256` of its UTF-8 content with LF-normalized line endings. Future changes require reopening and applicable re-review. [Lesson workflow](BOOK_CHARTER.md) · [Continuity ledger](CONTINUITY.md)

## Scope and length

Use the curricular `estimated_words` as a starting budget. Short foundational lessons generally need 600–1,200 words, standard technical lessons 1,200–2,500, and advanced mathematical lessons 2,000–4,000. A major applied case may exceed that range if its assumptions, arithmetic or validation merit space. Adjust a lesson's draft budget around its objectives, prerequisite refresh and exercise complexity. Extra background, longer proofs and complete implementations can live in an approved appendix or companion.

Summing the candidate lesson estimates yields 260,700–441,200 words across 13 parts, 50 chapters and 201 lessons. At an illustrative 400 words per text page, that is about 650–1,100 text-equivalent pages. Equations, code, figures, references and front matter change eventual pagination. The estimates use two main lesson ranges and are an early aggregate budget. The author should decide the target length and which extensions fit appendices or companion material before setting release scope. [Canonical lesson inventory](CURRICULUM.yaml)
