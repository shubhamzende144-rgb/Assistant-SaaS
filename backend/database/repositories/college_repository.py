from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import College
from .base_repository import BaseRepository

class CollegeRepository(BaseRepository[College]):
    """Repository skeleton for College model data access operations."""

    def __init__(self, db: Session):
        super().__init__(College, db)

    def get_by_slug(self, slug: str) -> Optional[College]:
        """Fetch a single college by slug."""
        return self.db.query(College).filter(College.slug == slug).first()

    def get_by_email(self, email: str) -> Optional[College]:
        """Fetch a college by official email address."""
        return self.db.query(College).filter(College.official_email == email).first()

    def get_by_status(self, status: str = "active") -> List[College]:
        """Fetch colleges filtered by status."""
        return self.db.query(College).filter(College.status == status).all()
