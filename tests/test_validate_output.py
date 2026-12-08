import json
import unittest
from pathlib import Path

from scripts.validate_output import validate_report


ROOT = Path(__file__).resolve().parents[1]


class ReportValidationTests(unittest.TestCase):
    def setUp(self):
        sample_path = ROOT / "examples" / "sample_evaluation.json"
        self.report = json.loads(sample_path.read_text(encoding="utf-8"))

    def test_sample_is_valid(self):
        self.assertEqual(validate_report(self.report), [])

    def test_missing_top_level_field_is_detected(self):
        del self.report["criteria"]
        self.assertTrue(any("criteria" in error for error in validate_report(self.report)))

    def test_invalid_evidence_status_is_detected(self):
        self.report["criteria"][0]["evidence_status"] = "perfect"
        self.assertTrue(any("evidence_status" in error for error in validate_report(self.report)))

    def test_missing_nested_evidence_field_is_detected(self):
        del self.report["criteria"][0]["evidence"][0]["relevance"]
        self.assertTrue(any("relevance" in error for error in validate_report(self.report)))

    def test_unexpected_nested_field_is_detected(self):
        self.report["criteria"][0]["evidence"][0]["candidate_guess"] = "yes"
        self.assertTrue(any("candidate_guess" in error for error in validate_report(self.report)))

    def test_not_found_may_have_empty_evidence(self):
        item = self.report["criteria"][1]
        item["evidence_status"] = "not_found"
        item["evidence"] = []
        self.assertEqual(validate_report(self.report), [])

    def test_non_object_report_is_rejected(self):
        self.assertTrue(validate_report(["not", "an", "object"]))


if __name__ == "__main__":
    unittest.main()
