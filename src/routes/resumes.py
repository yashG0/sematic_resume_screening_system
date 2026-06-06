from pathlib import Path
from typing import cast
from uuid import uuid4

from aiofiles import open as async_open
from fastapi import APIRouter, File, HTTPException, UploadFile, status

from src.constants import UPLOAD_DIR
from src.models.resume import Candidate
from src.repositories.resume_repository import resume_repository
from src.schemas.resume import CandidateDetail, CandidateOut
from src.services.candidate_ingestion_service import candidate_ingestion_service
from src.utils import extract_data_from_zip, to_candidate_detail, to_candidate_out

resume_routes = APIRouter(prefix="/resumes", tags=["Resume"])

UPLOAD_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


@resume_routes.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_resume(resume_file: UploadFile) -> dict[str, str]:
    if resume_file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed",
        )

    unique_filename = f"{uuid4()}_resume.pdf"
    file_path = UPLOAD_DIR / unique_filename
    async with async_open(file_path, "wb") as f:
        while chunk := await resume_file.read(size=1024 * 1024):
            await f.write(chunk)

    candidate = await candidate_ingestion_service.ingest(file_path)

    candidate_data = Candidate(
        email=candidate.get("email", None),
        phone=candidate.get("phone", None),
        resume_text=candidate.get("resume_text", ""),
        resume_path=candidate.get("resume_path", ""),
        embedding=candidate.get("embedding", list()),
    )
    candidate_id: str = await resume_repository.create(candidate_data)
    return {"candidate_id": candidate_id, "message": "Resume uploaded successfully"}


@resume_routes.get(
    "", response_model=list[CandidateOut], status_code=status.HTTP_200_OK
)
async def get_all_resumes() -> list[CandidateOut]:
    resumes: list[dict] = await resume_repository.list_all()
    return [to_candidate_out(resume) for resume in resumes]


@resume_routes.get(
    "/{candidate_id}", response_model=CandidateDetail, status_code=status.HTTP_200_OK
)
async def get_resume_by_id(resume_id: str) -> CandidateDetail:
    resume = await resume_repository.get(resume_id)
    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found",
        )
    return to_candidate_detail(resume)


@resume_routes.post("/bulk-upload", status_code=status.HTTP_201_CREATED)
async def upload_bulk_resume(zip_file: UploadFile) -> dict[str, int]:
    if zip_file.filename is None:
        raise HTTPException(
            status_code=400,
            detail="Filename is missing",
        )

    if not zip_file.filename.lower().endswith(".zip"):
        raise HTTPException(
            status_code=400,
            detail="Only ZIP files are allowed",
        )

    unique_zip_filename = f"{uuid4()}_resume.zip"
    zip_path: Path = UPLOAD_DIR / unique_zip_filename

    async with async_open(zip_path, "wb") as f:
        while chunk := await zip_file.read(1024 * 1024):
            await f.write(chunk)

    extract_dir = UPLOAD_DIR / f"bulk_{uuid4()}"
    extract_dir.mkdir(exist_ok=True, parents=True)

    pdf_files = extract_data_from_zip(zip_path, extract_dir)
    candidate_ids: list[str] = []
    for pdf_file in pdf_files:
        candidate = cast(Candidate, await candidate_ingestion_service.ingest(pdf_file))
        candidate_id = await resume_repository.create(candidate)
        candidate_ids.append(candidate_id)

    zip_path.unlink(missing_ok=True)
    return {
        "processed": len(candidate_ids),
    }
