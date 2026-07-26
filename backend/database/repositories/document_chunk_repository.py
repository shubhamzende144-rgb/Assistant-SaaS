from typing import List
from sqlalchemy.orm import Session
from database.models import DocumentChunk
from .base_repository import BaseRepository

class DocumentChunkRepository(BaseRepository[DocumentChunk]):
    """Repository for DocumentChunk data access operations."""

    def __init__(self, db: Session):
        super().__init__(DocumentChunk, db)

    def create_many(self, chunks_data: List[dict]) -> List[DocumentChunk]:
        """Bulk insert multiple document chunks into PostgreSQL."""
        chunk_objects = [DocumentChunk(**item) for item in chunks_data]
        self.db.add_all(chunk_objects)
        self.db.commit()
        for obj in chunk_objects:
            self.db.refresh(obj)
        return chunk_objects

    def get_by_document(self, document_id: str) -> List[DocumentChunk]:
        """Fetch all chunks for a specific document ordered by chunk_index."""
        return self.db.query(DocumentChunk).filter(
            DocumentChunk.document_id == document_id
        ).order_by(DocumentChunk.chunk_index.asc()).all()
