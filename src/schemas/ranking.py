from typing import TypedDict


class RankingRequest(TypedDict):
    job_description: str
    top_k: int


class RankedCandidate(TypedDict):
    id: str
    email: str | None
    phone: str | None
    score: float
