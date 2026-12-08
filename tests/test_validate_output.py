
import json
import unittest
from pathlib import Path

from scripts.validate_output import validate_report


class ReportValidationTests(unittest.TestCase):

    def setUp(self):
        path = (
            Path(__file__).parents[1]
            / "examples"
            / "sample_evaluation.json"
        )

        self.report = json.loads(
            path.read_text(encoding="utf-8")
        )

    def test_sample_is_valid(self):
        self.assertEqual(
            validate_report(self.report),
            []
        )

    def test_missing_field_is_detected(self):
        del self.report["criteria"]

        self.assertTrue(
            any(
                "criteria" in error
                for error in validate_report(self.report)
            )
        )

    def test_bad_status_is_detected(self):
        self.report["criteria"][0][
            "evidence_status"
        ] = "perfect"

        self.assertTrue(
            any(
                "evidence_status" in error
                for error in validate_report(self.report)
            )
        )


if __name__ == "__main__":
    unittest.main()
