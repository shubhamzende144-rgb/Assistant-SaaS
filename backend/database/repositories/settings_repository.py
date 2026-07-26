from typing import Optional
from sqlalchemy.orm import Session
from database.models import Setting
from .base_repository import BaseRepository

class SettingRepository(BaseRepository[Setting]):
    """Repository managing College workspace settings and custom branding."""

    def __init__(self, db: Session):
        super().__init__(Setting, db)

    def get_by_college_id(self, college_id: str) -> Optional[Setting]:
        """Fetch settings for a target college tenant."""
        return self.db.query(Setting).filter(Setting.college_id == college_id).first()
