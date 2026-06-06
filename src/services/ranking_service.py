from typing import Any
from sentence_transformers.util import cos_sim

from src.repositories.resume_repository import resume_repository
from src.services.embedding_service import embedding_service


class RankingService:
    async def rank(
        self,
        job_description: str,
        top_k: int = 10,
    ) -> list[dict[str, Any]]:
        jd_embedding = embedding_service.generate_embedding(job_description)
        candidates = await resume_repository.list_for_ranking()

        ranked_candidates = []
        for candidate in candidates:
            score = float(cos_sim(jd_embedding, candidate["embedding"]))
            ranked_candidates.append({"candidate": candidate, "score": score})

        ranked_candidates.sort(key=lambda item: item["score"], reverse=True)
        return ranked_candidates[:top_k]


ranking_service = RankingService()
    