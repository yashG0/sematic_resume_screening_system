from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

from src.routes.ranking import ranking_routes
from src.routes.resumes import resume_routes
from src.services.embedding_service import embedding_service

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    embedding_service.load_model()
    yield


app = FastAPI(
    title="Semantic Resume Screening System",
    lifespan=lifespan,
)


app.include_router(resume_routes)
app.include_router(ranking_routes)
