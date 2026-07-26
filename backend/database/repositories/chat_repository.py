from typing import List
from sqlalchemy.orm import Session
from database.models import ChatHistory
from .base_repository import BaseRepository

class ChatHistoryRepository(BaseRepository[ChatHistory]):
    """Repository managing student RAG chat history and citation records."""

    def __init__(self, db: Session):
        super().__init__(ChatHistory, db)

    def get_session_messages(self, session_id: str, limit: int = 50) -> List[ChatHistory]:
        """Fetch messages belonging to a chat session ordered chronologically."""
        return self.db.query(ChatHistory).filter(
            ChatHistory.session_id == session_id
        ).order_by(ChatHistory.created_at.asc()).limit(limit).all()

    def list_student_sessions(self, college_id: str, student_id: str) -> List[str]:
        """List distinct chat session IDs for a student."""
        results = self.db.query(ChatHistory.session_id).filter(
            ChatHistory.college_id == college_id,
            ChatHistory.student_id == student_id
        ).distinct().all()
        return [r[0] for r in results]
