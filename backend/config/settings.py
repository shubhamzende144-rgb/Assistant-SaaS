from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "CampusAI SaaS Platform"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"
    SECRET_KEY: str = "default-secret-key-change-in-production"

    # PostgreSQL Database
    POSTGRES_USER: str = "shubhamzende"
    POSTGRES_PASSWORD: str = ""
    POSTGRES_DB: str = "campus_ai"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    DATABASE_URL: str = "postgresql+psycopg2://shubhamzende@localhost:5432/campus_ai"

    # Chroma Vector DB
    CHROMADB_HOST: str = "localhost"
    CHROMADB_PORT: int = 8001
    CHROMADB_PATH: str = "./data/chromadb"
    CHROMADB_COLLECTION_PREFIX: str = "campus_ai_"

    # JWT Security
    JWT_SECRET_KEY: str = "default-jwt-secret-key"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Storage Settings
    STORAGE_TYPE: str = "local"
    LOCAL_STORAGE_BASE_PATH: str = "./storage"

    # AI Model Settings
    LLM_PROVIDER: str = "openai"
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL_NAME: str = "gpt-4o-mini"
    EMBEDDING_MODEL_NAME: str = "all-MiniLM-L6-v2"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=True)

settings = Settings()
