from io import BytesIO
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile

from src.constants import UPLOAD_DIR
from src.schemas.resume import CandidateDetail, CandidateOut


def to_candidate_out(doc: dict) -> CandidateOut:
    return {
        "candidate_id": str(doc["_id"]),
        "email": doc["email"],
        "phone": doc["phone"],
    }


def to_candidate_detail(doc: dict) -> CandidateDetail:
    return {
        "candidate_id": str(doc["_id"]),
        "email": doc["email"],
        "phone": doc["phone"],
        "resume_text": doc["resume_text"],
    }


def extract_data_from_zip(zip_file_path: Path, extract_dir: Path) -> list[Path]:
    with ZipFile(zip_file_path) as z:
        z.extractall(extract_dir)
    return list(extract_dir.rglob("*.pdf"))


def convert_pdf_names_to_uuid(
    pdf_dir: Path,
) -> list[Path]:
    renamed_files = []

    for pdf_file in pdf_dir.rglob("*.pdf"):
        new_path = pdf_file.parent / f"{uuid4()}_resume.pdf"
        pdf_file.rename(new_path)
        renamed_files.append(new_path)

    return renamed_files
