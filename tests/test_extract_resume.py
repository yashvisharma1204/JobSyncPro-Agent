
import tempfile
import unittest
from pathlib import Path

from scripts.extract_resume import (
    extract_resume_text,
    ResumeExtractionError
)


class ExtractionTests(unittest.TestCase):

    def test_txt_extraction(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "resume.txt"

            path.write_text(
                "  Python  \nBackend APIs\n",
                encoding="utf-8"
            )

            self.assertEqual(
                extract_resume_text(path),
                "Python\nBackend APIs"
            )

    def test_rejects_unsupported_format(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "resume.rtf"
            path.write_text("x")

            with self.assertRaises(ResumeExtractionError):
                extract_resume_text(path)

    def test_rejects_empty_text(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "resume.txt"
            path.write_text("  ")

            with self.assertRaises(ResumeExtractionError):
                extract_resume_text(path)


if __name__ == "__main__":
    unittest.main()
