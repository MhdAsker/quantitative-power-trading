"""Regression tests for Phase 05 publication and approval guards."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate_code_snippets
import validate_cross_references
import validate_figures
import validate_manuscript
from manuscript_source import REFERENCE, parts
from validation_common import ROOT


LESSON = """---
title: "Unit conversion"
lesson-id: P01.C01.L01
chapter-id: P01.C01
lesson-anchor: sec-p01-c01-l01
---

## Units {#sec-p01-c01-l01}

### Interval duration
"""


class ManuscriptPublicationTests(unittest.TestCase):
    def test_root_render_excludes_raw_lesson_inputs(self):
        source = "manuscript/chapters/p01-c01-l01-units.qmd"
        for render_input in (source, "manuscript/chapters/*.qmd", "**/*.qmd"):
            config = f'project:\n  render:\n    - "{render_input}"\n'
            self.assertTrue(validate_manuscript.public_render_errors(config, [source]))
        self.assertTrue(validate_manuscript.public_render_errors("project:\n  type: book\n", [source]))
        root_config = "project:\n  render:\n    - index.qmd\n    - book/chapter.qmd\n"
        self.assertEqual(validate_manuscript.public_render_errors(root_config, [source]), [])

    def test_book_lesson_contract_uses_curriculum_anchor(self):
        self.assertEqual(validate_manuscript.lesson_errors(LESSON, "P01.C01.L01"), [])
        wrong = LESSON.replace("### Interval duration", "#### Interval duration")
        self.assertIn("heading level conflicts with the lesson hierarchy",
                      validate_manuscript.lesson_errors(wrong, "P01.C01.L01"))

    def test_approval_digest_detects_post_approval_edits(self):
        path = "manuscript/chapters/p01-c01-l01-units.qmd"
        event = {"manuscript": path, "manuscript_sha256": validate_manuscript.manuscript_digest(LESSON)}
        self.assertEqual(validate_manuscript.validate_approved(LESSON.replace("\n", "\r\n"), path, event), [])
        self.assertTrue(validate_manuscript.validate_approved(LESSON + "\nChanged after review.", path, event))
        self.assertTrue(validate_manuscript.validate_approved(LESSON, "another.qmd", event))

    def test_baseline_requires_existing_approval_history_to_stay_immutable(self):
        approval = {"section_id": "P01.C01.L01", "to_status": "approved", "manuscript_sha256": "a" * 64}
        baseline = {"history": [approval]}
        reopen = {"section_id": "P01.C01.L01", "to_status": "authorized"}
        self.assertEqual(validate_manuscript.compare_section_history({"history": [approval, reopen]}, baseline), [])
        self.assertTrue(validate_manuscript.compare_section_history({"history": [reopen]}, baseline))
        revised = {**approval, "manuscript_sha256": "b" * 64}
        self.assertTrue(validate_manuscript.compare_section_history({"history": [revised]}, baseline))

    def test_crossrefs_ignore_code_fences_and_inline_literals(self):
        source = """See @eq-energy and `@eq-not-a-citation`.

$$E=P\\Delta t.$$ {#eq-energy}

```{python}
#| label: lst-energy
print("@eq-in-code")
```
"""
        labels, prose = validate_cross_references.collect(source)
        self.assertEqual(labels, ["eq-energy", "lst-energy"])
        self.assertEqual(REFERENCE.findall(prose), ["eq-energy"])

    def test_figure_file_caption_and_alt_are_independent_requirements(self):
        owner = ROOT / "manuscript" / "chapter.qmd"
        errors = validate_figures.inspect("![](absent.png){#fig-units}", owner)
        self.assertTrue(any("missing figure file" in error for error in errors))
        self.assertTrue(any("lacks a caption" in error for error in errors))
        self.assertTrue(any("lacks fig-alt" in error for error in errors))

    def test_listing_must_have_a_prose_reference_and_valid_python(self):
        source = """```{python}
#| label: lst-cost
#| lst-cap: Cost by interval
print(
```
"""
        errors, _ = validate_code_snippets.inspect(source, "test.qmd")
        self.assertTrue(any("missing prose reference" in error for error in errors))
        self.assertTrue(any("Python syntax error" in error for error in errors))

    def test_visible_provenance_needed_for_illustrative_inputs(self):
        source = "---\ndata-basis: illustrative\n---\n\nTwo values are available."
        errors, _ = validate_code_snippets.inspect(source, "test.qmd")
        self.assertEqual(len(errors), 1)
        self.assertIn("illustrative inputs", errors[0])

    def test_frontmatter_is_separate_from_captioned_listing(self):
        source = """---
title: A fixture
data-basis: illustrative
---

@lst-cost sums two illustrative figures.

```{python}
#| label: lst-cost
#| lst-cap: "Illustrative sum."
print(sum([40, 100]))
```
"""
        metadata, prose, cells = parts(source)
        self.assertEqual(metadata["data-basis"], "illustrative")
        self.assertEqual(cells[0].options["lst-cap"], "Illustrative sum.")
        self.assertNotIn("print", prose)
        self.assertEqual(validate_code_snippets.inspect(source, "test.qmd"), ([], []))
