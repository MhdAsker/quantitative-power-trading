"""Regression checks for the Phase 03 validation gates."""

from copy import deepcopy
import json
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_curriculum as curriculum
from validation_common import load_progress


class CurriculumValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = curriculum.load_curriculum()
        cls.schema = json.loads(curriculum.read_text("LESSON_SCHEMA.yaml"))
        cls.registry = json.loads(curriculum.read_text("CONCEPT_REGISTRY.yaml"))
        cls.catalog = curriculum.read_text("docs/RESEARCH_SOURCE_CATALOG.md")
        cls.families = set(re.findall(r"^## ([A-Z]+)\s*$", cls.catalog, re.MULTILINE))

    def test_current_curriculum_and_views(self):
        self.assertEqual(curriculum.validate()[0], [])

    def test_duplicate_lesson_title(self):
        bad = deepcopy(self.data)
        _, lessons = curriculum.inventory(bad)
        lessons[1]["title"] = lessons[0]["title"].upper()
        errors = curriculum.validate_structure(bad, self.schema, self.families)
        self.assertTrue(any("duplicate lesson title" in error for error in errors))

    def test_duplicate_lesson_id(self):
        bad = deepcopy(self.data)
        _, lessons = curriculum.inventory(bad)
        lessons[1]["id"] = lessons[0]["id"]
        errors = curriculum.validate_structure(bad, self.schema, self.families)
        self.assertIn(f"duplicate lesson ID: {lessons[0]['id']}", errors)

    def test_missing_math_specification(self):
        bad = deepcopy(self.data)
        _, lessons = curriculum.inventory(bad)
        del lessons[0]["mathematics"]["required_treatment"]
        errors = curriculum.validate_structure(bad, self.schema, self.families)
        self.assertTrue(any("invalid or missing mathematics" in error for error in errors))

    def test_hidden_forward_and_circular_prerequisite(self):
        _, lessons = curriculum.inventory(deepcopy(self.data))
        lessons[0]["prerequisites"] = [lessons[1]["id"]]
        errors = curriculum.validate_graph(lessons, self.data["ordering_checks"])
        self.assertTrue(any("cycle" in error for error in errors))
        self.assertTrue(any("must come earlier" in error for error in errors))

    def test_duplicate_concept_introduction(self):
        _, lessons = curriculum.inventory(deepcopy(self.data))
        lessons[1]["introduces"].append("mw")
        errors = curriculum.validate_concepts(self.registry, lessons)
        self.assertTrue(any("duplicate formal introduction" in error for error in errors))

    def test_unknown_concept_owner(self):
        registry = deepcopy(self.registry)
        registry["concepts"][0]["introduced_at"] = "P99.C01.L01"
        _, lessons = curriculum.inventory(self.data)
        errors = curriculum.validate_concepts(registry, lessons)
        self.assertTrue(any("does not formally introduce" in error for error in errors))

    def test_missing_research_role_and_bad_source(self):
        bad = deepcopy(self.data)
        chapters, _ = curriculum.inventory(bad)
        del chapters[0]["research_roles"]["Open questions"]
        chapters[1]["research_roles"]["Official market documentation"]["sources"] = ["GRID-999"]
        errors = curriculum.validate_audit_metadata(bad, load_progress(), self.catalog)
        self.assertEqual(sum("evidence roles or source references" in error for error in errors), 2)

    def test_unknown_inline_lesson_link(self):
        _, lessons = curriculum.inventory(deepcopy(self.data))
        lessons[0]["theory"] += " See P90.C90.L90."
        self.assertIn("P90.C90.L90", curriculum.validate_text_references(lessons)[0])

    def test_invalid_version_status_and_candidate_activation(self):
        ledger = load_progress()
        ledger["project"]["curriculum_status"] = "ready-enough"
        ledger["project"]["curriculum_version"] = "1.0.0"
        errors = curriculum.validate_audit_metadata(self.data, ledger, self.catalog)
        self.assertIn("invalid live curriculum status", errors)
        self.assertIn("progress curriculum version disagrees with canonical data", errors)
        ledger["project"]["curriculum_status"] = "candidate"
        ledger["active_section"] = "P01.C01.L01"
        errors = curriculum.validate_audit_metadata(self.data, ledger, self.catalog)
        self.assertIn("candidate curriculum cannot authorize lessons or record approval", errors)

    def test_stale_generated_view(self):
        original = curriculum.read_text
        def stale(path):
            return "stale" if path == "COMPETENCY_MAP.md" else original(path)
        with patch.object(curriculum, "read_text", side_effect=stale):
            errors, _ = curriculum.validate()
        self.assertIn("missing or stale generated view: COMPETENCY_MAP.md", errors)


if __name__ == "__main__":
    unittest.main()
