from typing import TypedDict


class Candidate(TypedDict):
    email: str | None
    phone: str | None
    resume_text: str
    embedding: list[float]
    resume_path: str
