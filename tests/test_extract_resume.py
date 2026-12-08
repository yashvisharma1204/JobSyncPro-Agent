import tempfile
import unittest
from pathlib import Path

from docx import Document
from pypdf import PdfReader, PdfWriter

from scripts.extract_resume import extract_resume_text, ResumeExtractionError


class ExtractionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_txt_extraction(self):
        path = self.folder / "resume.txt"
        path.write_text("  Python  \nBackend APIs\n", encoding="utf-8")
        self.assertEqual(extract_resume_text(path), "Python\nBackend APIs")

    def test_docx_paragraph_and_table_extraction(self):
        path = self.folder / "resume.docx"
        doc = Document()
        doc.add_paragraph("Backend Engineer")
        table = doc.add_table(rows=1, cols=2)
        table.cell(0, 0).text = "Python"
        table.cell(0, 1).text = "PostgreSQL"
        doc.save(path)

        result = extract_resume_text(path)
        self.assertIn("Backend Engineer", result)
        self.assertIn("Python", result)
        self.assertIn("PostgreSQL", result)

    def test_rejects_unsupported_format(self):
        path = self.folder / "resume.rtf"
        path.write_text("x", encoding="utf-8")
        with self.assertRaises(ResumeExtractionError):
            extract_resume_text(path)

    def test_rejects_empty_text(self):
        path = self.folder / "resume.txt"
        path.write_text("  ", encoding="utf-8")
        with self.assertRaises(ResumeExtractionError):
            extract_resume_text(path)

    def test_rejects_encrypted_pdf(self):
        path = self.folder / "encrypted.pdf"
        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        writer.encrypt("test-password")
        with path.open("wb") as stream:
            writer.write(stream)

        with self.assertRaises(ResumeExtractionError):
            extract_resume_text(path)

    def test_rejects_malformed_pdf(self):
        path = self.folder / "broken.pdf"
        path.write_bytes(b"this is not a PDF")
        with self.assertRaises(ResumeExtractionError):
            extract_resume_text(path)


if __name__ == "__main__":
    unittest.main()
