from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import Document, DocumentChunk
from .base_repository import BaseRepository

class DocumentRepository(BaseRepository[Document]):
    """Repository managing institutional documents."""

    def __init__(self, db: Session):
        super().__init__(Document, db)

    def list_college_documents(self, college_id: str, skip: int = 0, limit: int = 100) -> List[Document]:
        """Fetch documents uploaded for target college workspace."""
        return self.db.query(Document).filter(
            Document.college_id == college_id
        ).order_by(Document.created_at.desc()).offset(skip).limit(limit).all()

    def get_unindexed_documents(self, college_id: str) -> List[Document]:
        """Fetch documents awaiting ChromaDB vector indexing."""
        return self.db.query(Document).filter(
            Document.college_id == college_id,
            Document.is_indexed == False
        ).all()


class DocumentChunkRepository(BaseRepository[DocumentChunk]):
    """Repository managing text chunks extracted from documents."""

    def __init__(self, db: Session):
        super().__init__(DocumentChunk, db)

    def get_chunks_by_document(self, document_id: str) -> List[DocumentChunk]:
        """Fetch all chunks belonging to a document ordered by index."""
        return self.db.query(DocumentChunk).filter(
            DocumentChunk.document_id == document_id
        ).order_by(DocumentChunk.chunk_index.asc()).all()
