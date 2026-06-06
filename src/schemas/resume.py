from typing import TypedDict

from bson import ObjectId


class CandidateOut(TypedDict):
    candidate_id: str
    email: str | None
    phone: str | None


class CandidateDetail(TypedDict):
    id: str
    email: str | None
    phone: str | None
    resume_text: str
