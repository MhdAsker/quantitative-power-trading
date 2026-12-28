"""Regression checks for the research library's evidence boundaries."""

from copy import deepcopy
from pathlib import Path
import sys
import unittest


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import generate_research_map
import validate_bibliography
import validate_claim_evidence
import validate_market_rules
import validate_research
from research_common import load, source_records
from validation_common import curriculum_section_ids


class ResearchValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = source_records()
        cls.claims = load("claim-register.yaml")["claims"]
        cls.documents = load("market-document-register.yaml")["documents"]
        cls.rules = load("market-rule-register.yaml")["rules"]
        cls.lessons = set(curriculum_section_ids())

    def test_library_and_generated_maps(self):
        self.assertEqual(validate_research.validate()[0], [])
        data, _ = generate_research_map.build()
        self.assertEqual({row["lesson_id"] for row in data["lessons"]}, self.lessons)
        self.assertTrue(all(row["readiness"] != "READY_FOR_WRITING" for row in data["lessons"]))

    def test_bibliography_syntax(self):
        self.assertEqual(
            validate_bibliography.parse_bibliography("@misc{bk, author = {{An Institution}}, title = {Title},}"),
            [("bk", {"author": "{An Institution}", "title": "Title"})],
        )
        with self.assertRaises(ValueError):
            validate_bibliography.parse_bibliography("@misc{bk, title={incomplete}")

    def test_duplicate_source_doi_and_missing_version(self):
        bad = deepcopy(self.sources)
        first = next(row for row in bad if row.get("doi"))
        other = next(row for row in bad if row["id"] != first["id"])
        other.update(doi="https://doi.org/" + first["doi"].upper(), version_history=[])
        errors, _ = validate_research.validate_sources(bad, self.lessons)
        self.assertTrue(any("duplicate source DOI" in err for err in errors))
        self.assertIn(f"{other['id']}: no source version trail", errors)

    def test_verified_claim_needs_inspected_direct_passage(self):
        claim = deepcopy(self.claims[0])
        selected = claim["evidence"][0]["source_id"]
        bad = deepcopy(self.sources)
        next(row for row in bad if row["id"] == selected)["content_status"] = "abstract_only"
        errors = validate_claim_evidence.validate(bad, [claim])
        self.assertTrue(any("requires an inspected source" in err for err in errors))

    def test_approval_needs_distinct_review_identity(self):
        claim = deepcopy(self.claims[0])
        claim["verification_status"] = "approved"
        claim["reviewer"] = claim["researcher"]
        errors = validate_claim_evidence.validate(self.sources, [claim])
        self.assertTrue(any("independent reviewer" in err for err in errors))

    def test_rule_requires_versioned_scope_and_valid_supersession(self):
        valid = deepcopy(self.rules[0])
        documents = deepcopy(self.documents)
        document = next(row for row in documents if row["id"] == valid["document_id"])
        document["supported_rules"] = [valid["id"], "RULE-997"]
        valid["effective_to"] = "2026-01-01"
        bad = deepcopy(valid)
        bad.update(id="RULE-997", effective_from=None, next_review=None, supersedes="RULE-999")
        errors = validate_market_rules.validate(self.sources, documents, [valid, bad])
        self.assertTrue(any("effective date" in err for err in errors))
        self.assertTrue(any("supersedes_rule_id" in err for err in errors))
        self.assertTrue(any("verification and review dates" in err for err in errors))
        other = deepcopy(valid)
        other["id"] = "RULE-997"
        errors = validate_market_rules.validate(self.sources, documents, [valid, other])
        self.assertTrue(any("overlapping verified rules" in err for err in errors))
        other.update(effective_from="2026-01-01", effective_to=None, supersedes_rule_id=valid["id"])
        self.assertEqual(validate_market_rules.validate(self.sources, documents, [*self.rules[1:], valid, other]), [])
        other["supersedes_rule_id"] = "RULE-999"
        errors = validate_market_rules.validate(self.sources, documents, [*self.rules[1:], valid, other])
        self.assertTrue(any("invalid superseded rule" in err for err in errors))

    def test_dataset_permission_needs_rights_locator(self):
        row = deepcopy(load("dataset-register.yaml")["datasets"][0])
        row["redistribution"] = "permitted"
        row.pop("licence_url", None)
        errors = validate_research.validate_datasets([row], {s["id"] for s in self.sources}, self.lessons)
        self.assertTrue(any("controlling rights URL" in err for err in errors))


if __name__ == "__main__":
    unittest.main()
