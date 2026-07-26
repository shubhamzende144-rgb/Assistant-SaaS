from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from .college_repository import CollegeRepository
from .user_repository import StudentRepository, AdminRepository
from .document_repository import DocumentRepository, DocumentChunkRepository
from .chat_repository import ChatHistoryRepository
from .connection_repository import ConnectionRepository
from .settings_repository import SettingRepository
from .audit_repository import AuditLogRepository

class RepositoryFactory:
    """Central Factory for instantiating data access repositories."""

    def __init__(self, db: Session):
        self.db = db
        self.colleges = CollegeRepository(db)
        self.students = StudentRepository(db)
        self.admins = AdminRepository(db)
        self.documents = DocumentRepository(db)
        self.document_chunks = DocumentChunkRepository(db)
        self.chat_history = ChatHistoryRepository(db)
        self.connections = ConnectionRepository(db)
        self.settings = SettingRepository(db)
        self.audit_logs = AuditLogRepository(db)

__all__ = [
    "BaseRepository",
    "CollegeRepository",
    "StudentRepository",
    "AdminRepository",
    "DocumentRepository",
    "DocumentChunkRepository",
    "ChatHistoryRepository",
    "ConnectionRepository",
    "SettingRepository",
    "AuditLogRepository",
    "RepositoryFactory",
]
