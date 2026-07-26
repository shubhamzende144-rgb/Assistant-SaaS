from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from database.models import AuditLog
from .base_repository import BaseRepository

class AuditLogRepository(BaseRepository[AuditLog]):
    """Repository managing platform audit logs and security event trails."""

    def __init__(self, db: Session):
        super().__init__(AuditLog, db)

    def log_action(
        self,
        action: str,
        resource_type: str,
        college_id: Optional[str] = None,
        user_id: Optional[str] = None,
        resource_id: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
        ip_address: Optional[str] = None
    ) -> AuditLog:
        """Create and persist a security audit log entry."""
        return self.create({
            "action": action,
            "resource_type": resource_type,
            "college_id": college_id,
            "user_id": user_id,
            "resource_id": resource_id,
            "details": details,
            "ip_address": ip_address,
        })

    def list_college_logs(self, college_id: str, skip: int = 0, limit: int = 100) -> List[AuditLog]:
        """Fetch security logs for a college tenant."""
        return self.db.query(AuditLog).filter(
            AuditLog.college_id == college_id
        ).order_by(AuditLog.created_at.desc()).offset(skip).limit(limit).all()
