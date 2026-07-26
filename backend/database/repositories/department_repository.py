from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import Department
from .base_repository import BaseRepository

class DepartmentRepository(BaseRepository[Department]):
    """Repository for Department data access operations."""

    def __init__(self, db: Session):
        super().__init__(Department, db)

    def get_by_code(self, college_id: str, code: str) -> Optional[Department]:
        """Fetch department by unique college code combination."""
        return self.db.query(Department).filter(
            Department.college_id == college_id,
            Department.code == code
        ).first()

    def list_by_college(self, college_id: str, skip: int = 0, limit: int = 100) -> List[Department]:
        """List departments belonging to a target college institution."""
        return self.db.query(Department).filter(
            Department.college_id == college_id
        ).offset(skip).limit(limit).all()
