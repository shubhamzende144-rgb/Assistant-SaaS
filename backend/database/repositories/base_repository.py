from typing import Generic, TypeVar, Type, Optional, List, Dict, Any
from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")

class BaseRepository(Generic[ModelType]):
    """Generic Base Repository providing standardized CRUD operations."""

    def __init__(self, model: Type[ModelType], db: Session):
        self.model = model
        self.db = db

    def get_by_id(self, id: Any) -> Optional[ModelType]:
        """Fetch single record by primary key."""
        return self.db.query(self.model).filter(self.model.id == id).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> List[ModelType]:
        """Fetch all records with offset pagination."""
        return self.db.query(self.model).offset(skip).limit(limit).all()

    def filter_by(self, **kwargs) -> List[ModelType]:
        """Filter records by attribute keyword arguments."""
        return self.db.query(self.model).filter_by(**kwargs).all()

    def find_one_by(self, **kwargs) -> Optional[ModelType]:
        """Find single record matching keyword filters."""
        return self.db.query(self.model).filter_by(**kwargs).first()

    def create(self, attributes: Dict[str, Any]) -> ModelType:
        """Instantiate and persist a new model record."""
        db_obj = self.model(**attributes)
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_obj: ModelType, attributes: Dict[str, Any]) -> ModelType:
        """Update existing record attributes."""
        for key, value in attributes.items():
            if hasattr(db_obj, key):
                setattr(db_obj, key, value)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def delete(self, id: Any) -> bool:
        """Delete a record by primary key."""
        db_obj = self.get_by_id(id)
        if db_obj:
            self.db.delete(db_obj)
            self.db.commit()
            return True
        return False

    def count(self, **kwargs) -> int:
        """Count records matching filter criteria."""
        query = self.db.query(self.model)
        if kwargs:
            query = query.filter_by(**kwargs)
        return query.count()
