from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import Course
from .base_repository import BaseRepository

class CourseRepository(BaseRepository[Course]):
    """Repository for Course data access operations."""

    def __init__(self, db: Session):
        super().__init__(Course, db)

    def get_by_code(self, college_id: str, code: str) -> Optional[Course]:
        """Fetch course by unique college code combination."""
        return self.db.query(Course).filter(
            Course.college_id == college_id,
            Course.code == code
        ).first()

    def list_by_college(
        self, 
        college_id: str, 
        department_id: Optional[str] = None, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[Course]:
        """List courses belonging to a target college institution with optional department filter."""
        query = self.db.query(Course).filter(Course.college_id == college_id)
        if department_id:
            query = query.filter(Course.department_id == department_id)
        return query.offset(skip).limit(limit).all()
