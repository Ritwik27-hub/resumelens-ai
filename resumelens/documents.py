"""Read text from supported resume formats without retaining uploaded files."""
from io import BytesIO
from pathlib import Path


def read_document(filename, content):
    suffix = Path(filename).suffix.lower()
    if suffix == ".txt":
        return content.decode("utf-8-sig")
    if suffix == ".pdf":
        from pypdf import PdfReader
        return "\n".join(page.extract_text() or "" for page in PdfReader(BytesIO(content)).pages)
    if suffix == ".docx":
        from docx import Document
        document = Document(BytesIO(content))
        lines = [p.text for p in document.paragraphs]
        lines.extend(cell.text for table in document.tables for row in table.rows for cell in row.cells)
        return "\n".join(lines)
    raise ValueError("Choose a TXT, PDF, or DOCX file.")
