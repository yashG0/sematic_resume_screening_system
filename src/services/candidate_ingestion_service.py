from pathlib import Path
from typing import Any

from src.services.embedding_service import embedding_service
from src.services.metadata_extraction_service import extract_metadata
from src.services.pdf_parser import pdf_to_text


class CandidateIngestionService:
    async def ingest(
        self,
        pdf_path: Path,
    ) -> dict[str, Any]:
        text = pdf_to_text(pdf_path)

        metadata = extract_metadata(text)

        embedding = embedding_service.generate_embedding(text)

        return {
            **metadata,
            "embedding": embedding,
            "resume_path": str(pdf_path),
        }


candidate_ingestion_service = CandidateIngestionService()
