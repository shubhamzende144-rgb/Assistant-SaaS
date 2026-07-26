from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import User
from .base_repository import BaseRepository

class UserRepository(BaseRepository[User]):
    """Repository skeleton for User model data access operations."""

    def __init__(self, db: Session):
        super().__init__(User, db)

    def get_by_email(self, email: str) -> Optional[User]:
        """Fetch user by unique email address."""
        return self.db.query(User).filter(User.email == email).first()

    def list_by_college(self, college_id: str, skip: int = 0, limit: int = 100) -> List[User]:
        """List users belonging to a target college tenant."""
        return self.db.query(User).filter(
            User.college_id == college_id,
            User.status == "active"
        ).offset(skip).limit(limit).all()

    def get_by_role(self, college_id: str, role: str) -> List[User]:
        """Fetch users belonging to a college filtered by role."""
        return self.db.query(User).filter(
            User.college_id == college_id,
            User.role == role
        ).all()
