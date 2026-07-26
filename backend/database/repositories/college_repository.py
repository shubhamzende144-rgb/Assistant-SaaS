from typing import Optional, List
from sqlalchemy.orm import Session
from database.models import College
from .base_repository import BaseRepository

class CollegeRepository(BaseRepository[College]):
    """Repository managing College SaaS tenant entities."""

    def __init__(self, db: Session):
        super().__init__(College, db)

    def get_by_slug(self, slug: str) -> Optional[College]:
        """Fetch college tenant by slug identifier."""
        return self.db.query(College).filter(College.slug == slug).first()

    def get_by_domain(self, domain: str) -> Optional[College]:
        """Fetch college tenant by domain URL."""
        return self.db.query(College).filter(College.domain == domain).first()

    def get_active_colleges(self) -> List[College]:
        """Fetch list of all active university tenants."""
        return self.db.query(College).filter(College.is_active == True).all()
