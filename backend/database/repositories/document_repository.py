from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import Document
from .base_repository import BaseRepository

class DocumentRepository(BaseRepository[Document]):
    """Repository for Document data access operations."""

    def __init__(self, db: Session):
        super().__init__(Document, db)

    def list_by_college(
        self, 
        college_id: str, 
        department_id: Optional[str] = None, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[Document]:
        """List documents belonging to a target college with optional department filter."""
        query = self.db.query(Document).filter(Document.college_id == college_id)
        if department_id:
            query = query.filter(Document.department_id == department_id)
        return query.order_by(Document.uploaded_at.desc()).offset(skip).limit(limit).all()
