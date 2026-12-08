
"""Lightweight text extraction for PDF, DOCX, and TXT resumes."""

from pathlib import Path
import argparse


class ResumeExtractionError(ValueError):
    pass


def extract_resume_text(path):
    path = Path(path)

    if not path.is_file():
        raise ResumeExtractionError(f"File does not exist: {path}")

    suffix = path.suffix.lower()

    try:
        if suffix == ".txt":
            text = path.read_text(
                encoding="utf-8",
                errors="replace"
            )

        elif suffix == ".pdf":
            from pypdf import PdfReader

            reader = PdfReader(str(path))

            if reader.is_encrypted:
                raise ResumeExtractionError(
                    "Encrypted PDFs are not supported."
                )

            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif suffix == ".docx":
            from docx import Document

            doc = Document(str(path))

            parts = [
                p.text for p in doc.paragraphs
                if p.text.strip()
            ]

            parts += [
                " | ".join(c.text.strip() for c in row.cells)
                for table in doc.tables
                for row in table.rows
            ]

            text = "\n".join(parts)

        else:
            raise ResumeExtractionError(
                "Supported formats: PDF, DOCX, TXT."
            )

    except ResumeExtractionError:
        raise

    except ImportError as exc:
        raise ResumeExtractionError(
            "Install dependencies from requirements.txt."
        ) from exc

    except Exception as exc:
        raise ResumeExtractionError(
            f"Could not extract document: {exc}"
        ) from exc

    text = "\n".join(
        line.strip() for line in text.splitlines()
    ).strip()

    if not text:
        raise ResumeExtractionError(
            "No selectable text found. "
            "Scanned PDFs need OCR; OCR is not included."
        )

    return text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument("file")
    parser.add_argument("-o", "--output")

    args = parser.parse_args()

    try:
        extracted = extract_resume_text(args.file)

    except ResumeExtractionError as exc:
        parser.error(str(exc))

    if args.output:
        Path(args.output).write_text(
            extracted + "\n",
            encoding="utf-8"
        )
    else:
        print(extracted)
