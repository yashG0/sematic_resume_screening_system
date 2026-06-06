from typing import TypedDict


class CandidateOut(TypedDict):
    candidate_id: str
    email: str | None
    phone: str | None


class CandidateDetail(TypedDict):
    candidate_id: str
    email: str | None
    phone: str | None
    resume_text: str | None
