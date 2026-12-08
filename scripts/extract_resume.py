"""Text extraction helpers for JobSyncPro-Agent.

Supports text-based PDF, DOCX, and TXT files. OCR for scanned/image-only
documents is intentionally out of scope.
"""
from pathlib import Path

from docx import Document
from pypdf import PdfReader
from pypdf.errors import PdfReadError


class ResumeExtractionError(Exception):
    """Raised when a resume cannot be safely converted into usable text."""


def _extract_pdf(path: Path) -> str:
    try:
        reader = PdfReader(str(path))
        if reader.is_encrypted:
            raise ResumeExtractionError(
                "The PDF is password-protected. Provide an unlocked PDF."
            )
        parts = []
        for page in reader.pages:
            page_text = page.extract_text() or ""
            if page_text.strip():
                parts.append(page_text)
        return "\n".join(parts)
    except ResumeExtractionError:
        raise
    except Exception as exc:
        raise ResumeExtractionError(f"Could not read PDF file: {exc}") from exc


def _extract_docx(path: Path) -> str:
    try:
        document = Document(str(path))
        parts = [p.text for p in document.paragraphs if p.text.strip()]
        for table in document.tables:
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if cells:
                    parts.append(" | ".join(cells))
        return "\n".join(parts)
    except Exception as exc:
        raise ResumeExtractionError(f"Could not read DOCX file: {exc}") from exc


def extract_resume_text(file_path) -> str:
    """Extract and normalize text from a PDF, DOCX, or TXT resume.

    Args:
        file_path: Path-like value pointing to the resume file.

    Returns:
        Extracted text with blank lines and surrounding whitespace removed.

    Raises:
        ResumeExtractionError: If the file is missing, unsupported, unreadable,
            encrypted, or contains no extractable text.
    """
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise ResumeExtractionError(f"Resume file does not exist: {path}")

    suffix = path.suffix.lower()
    try:
        if suffix == ".txt":
            raw_text = path.read_text(encoding="utf-8-sig")
        elif suffix == ".docx":
            raw_text = _extract_docx(path)
        elif suffix == ".pdf":
            raw_text = _extract_pdf(path)
        else:
            raise ResumeExtractionError(
                f"Unsupported file format '{suffix or '[no extension]'}'. "
                "Supported formats: PDF, DOCX, TXT."
            )
    except ResumeExtractionError:
        raise
    except UnicodeError as exc:
        raise ResumeExtractionError(f"Could not decode text file: {exc}") from exc
    except OSError as exc:
        raise ResumeExtractionError(f"Could not access resume file: {exc}") from exc

    normalized_lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
    result = "\n".join(normalized_lines)

    if not result:
        if suffix == ".pdf":
            raise ResumeExtractionError(
                "No selectable text was found in this PDF. It may be scanned or "
                "image-only; OCR is not supported by this extractor."
            )
        raise ResumeExtractionError("The resume contains no extractable text.")

    return result
