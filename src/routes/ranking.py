from typing import TypedDict


class RankedCandidate(TypedDict):
    id: str
    email: str | None
    phone: str | None
    score: float


class RankingRequest(TypedDict):
    job_description: str
    top_k: int
