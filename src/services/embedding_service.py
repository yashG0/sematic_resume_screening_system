from os import getenv

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()
LLM_MODEL: str | None = getenv("EMBEDDING_MODEL")

if LLM_MODEL is None:
    raise ValueError("Could not load AI model!")


class EmbeddingService:
    def __init__(self):
        self.model = None

    def load_model(self):
        if self.model is None:
            self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def generate_embedding(
        self,
        text: str,
    ) -> list[float]:
        if self.model is None:
            raise RuntimeError("Model not loaded")

        return self.model.encode(text).tolist()


embedding_service = EmbeddingService()
