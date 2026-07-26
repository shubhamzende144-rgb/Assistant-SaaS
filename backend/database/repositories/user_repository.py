from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import Student, Admin
from .base_repository import BaseRepository

class StudentRepository(BaseRepository[Student]):
    """Repository managing Student identity records."""

    def __init__(self, db: Session):
        super().__init__(Student, db)

    def get_by_email(self, email: str) -> Optional[Student]:
        """Fetch student by unique email address."""
        return self.db.query(Student).filter(Student.email == email).first()

    def get_by_student_id_number(self, college_id: str, student_id_number: str) -> Optional[Student]:
        """Fetch student by institutional ID number scoped to target college."""
        return self.db.query(Student).filter(
            Student.college_id == college_id,
            Student.student_id_number == student_id_number
        ).first()

    def list_by_college(self, college_id: str, skip: int = 0, limit: int = 100) -> List[Student]:
        """List students belonging to a target college tenant."""
        return self.db.query(Student).filter(
            Student.college_id == college_id,
            Student.is_active == True
        ).offset(skip).limit(limit).all()


class AdminRepository(BaseRepository[Admin]):
    """Repository managing College Admin identity records."""

    def __init__(self, db: Session):
        super().__init__(Admin, db)

    def get_by_email(self, email: str) -> Optional[Admin]:
        """Fetch admin by email address."""
        return self.db.query(Admin).filter(Admin.email == email).first()

    def list_by_college(self, college_id: str) -> List[Admin]:
        """List all administrators for a college tenant."""
        return self.db.query(Admin).filter(
            Admin.college_id == college_id,
            Admin.is_active == True
        ).all()
