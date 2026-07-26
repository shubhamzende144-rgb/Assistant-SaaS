from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentChunkResponse(BaseModel):
    """Schema for returning Document text chunk information."""
    id: str
    document_id: str
    chunk_index: int
    text: str
    character_count: int
    created_at: datetime

    class Config:
        from_attributes = True


class DocumentResponse(BaseModel):
    """Schema for returning Document metadata information."""
    id: str
    college_id: str
    uploaded_by: Optional[str] = None
    department_id: Optional[str] = None
    title: str
    file_name: str
    file_path: str
    file_size: int
    mime_type: str
    status: str
    uploaded_at: datetime
    processed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
