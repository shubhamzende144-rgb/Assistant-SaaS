import os
from pydantic_settings import BaseSettings

class DatabaseSettings(BaseSettings):
    """Database configuration module reading settings from .env file."""
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://shubhamzende@localhost:5432/campus_ai"
    )
    DB_POOL_SIZE: int = 10
    DB_MAX_OVERFLOW: int = 20
    DB_POOL_RECYCLE: int = 1800
    DB_ECHO: bool = False

    class Config:
        env_file = ".env"
        extra = "ignore"

db_settings = DatabaseSettings()
