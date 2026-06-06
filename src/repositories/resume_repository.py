from src.models.resume import Candidate
from bson import ObjectId

from src.core.database import candidates_collection


class ResumeRepository:
    async def create(
        self,
        candidate: Candidate,
    ) -> str:
        result = await candidates_collection.insert_one(candidate)

        return str(result.inserted_id)

    async def get(
        self,
        candidate_id: str,
    ):
        return await candidates_collection.find_one({"_id": ObjectId(candidate_id)})

    async def list_all(self):
        return await candidates_collection.find().to_list(length=None)

    async def delete(
        self,
        candidate_id: str,
    ):
        return await candidates_collection.delete_one({"_id": ObjectId(candidate_id)})
    

resume_repository = ResumeRepository()
