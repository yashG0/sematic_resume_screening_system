from dotenv import load_dotenv
from pymongo import AsyncMongoClient

from src.core.config import setting

load_dotenv()

client = AsyncMongoClient(setting.mongodb_uri)
database = client.get_database(setting.database_name)
candidates_collection = database.get_collection("candidates")
jobs_collection = database.get_collection("jobs")
search_history_collection = database.get_collection("search_history")
