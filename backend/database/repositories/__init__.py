from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from .college_repository import CollegeRepository
from .user_repository import UserRepository

class RepositoryFactory:
    """Repository Factory providing access to College and User repositories."""

    def __init__(self, db: Session):
        self.db = db
        self.colleges = CollegeRepository(db)
        self.users = UserRepository(db)

__all__ = [
    "BaseRepository",
    "CollegeRepository",
    "UserRepository",
    "RepositoryFactory",
]
