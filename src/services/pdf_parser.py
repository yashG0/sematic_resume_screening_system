from pathlib import Path

from pymupdf import open as pdf_open


def pdf_to_text(pdf_path: Path) -> str:
    if not (pdf_path.is_file() or pdf_path.exists()):
        raise FileNotFoundError(f"{pdf_path} doesn't exists!")

    with pdf_open(pdf_path) as doc:
        return "\n".join(page.get_text() for page in doc).strip()
