from os import getenv

from pydantic_settings import BaseSettings, SettingsConfigDict

mongo_db_url: str | None = getenv("MONGODB_URL")
db_name: str | None = getenv("DB_NAME")

if mongo_db_url is None or db_name is None:
    raise ValueError("Database Could not be load!")


class Settings(BaseSettings):
    mongodb_uri: str
    database_name: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


setting = Settings(mongodb_uri=mongo_db_url, database_name=db_name)
