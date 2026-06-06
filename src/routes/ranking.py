from typing import Any

from fastapi import APIRouter

from src.schemas.ranking import RankedCandidate, RankingRequest
from src.services.ranking_service import ranking_service

ranking_routes = APIRouter(prefix="/ranking", tags=["Ranking"])


@ranking_routes.post("", response_model=list[RankedCandidate])
async def get_ranking(jd_details: RankingRequest):
    res: list[dict[str, Any]] = await ranking_service.rank(
        jd_details["job_description"], jd_details["top_k"]
    )
    return [
        RankedCandidate(
            id=str(r["candidate"]["_id"]),
            email=r["candidate"]["email"],
            phone=r["candidate"]["phone"],
            score=r["score"],
        )
        for r in res
    ]
