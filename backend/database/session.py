from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from .config import db_settings

# SQLAlchemy 2.0 Engine creation with psycopg v3 driver support
engine = create_engine(
    db_settings.DATABASE_URL,
    pool_size=db_settings.DB_POOL_SIZE,
    max_overflow=db_settings.DB_MAX_OVERFLOW,
    pool_recycle=db_settings.DB_POOL_RECYCLE,
    pool_pre_ping=True,
    echo=db_settings.DB_ECHO,
)

# SessionLocal factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False,
)

def get_db() -> Generator[Session, None, None]:
    """FastAPI Dependency for database session management."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
