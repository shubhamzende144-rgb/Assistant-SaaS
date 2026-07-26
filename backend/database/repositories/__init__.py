from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from .college_repository import CollegeRepository

class RepositoryFactory:
    """Repository Factory providing access to College repository."""

    def __init__(self, db: Session):
        self.db = db
        self.colleges = CollegeRepository(db)

__all__ = [
    "BaseRepository",
    "CollegeRepository",
    "RepositoryFactory",
]
