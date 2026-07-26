from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import Connection
from .base_repository import BaseRepository

class ConnectionRepository(BaseRepository[Connection]):
    """Repository managing student institutional account connections (ERP, LMS, Library)."""

    def __init__(self, db: Session):
        super().__init__(Connection, db)

    def get_student_connections(self, student_id: str) -> List[Connection]:
        """Fetch all connected accounts for a student."""
        return self.db.query(Connection).filter(
            Connection.student_id == student_id,
            Connection.is_connected == True
        ).all()

    def get_by_provider(self, student_id: str, provider_type: str) -> Optional[Connection]:
        """Fetch target provider connection for a student."""
        return self.db.query(Connection).filter(
            Connection.student_id == student_id,
            Connection.provider_type == provider_type
        ).first()
