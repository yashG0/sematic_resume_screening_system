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
