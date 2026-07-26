from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class DepartmentCreate(BaseModel):
    """Schema for creating a new Department."""
    college_id: str = Field(..., description="Target college institution ID")
    name: str = Field(..., min_length=2, max_length=255, description="Full department name")
    code: str = Field(..., min_length=2, max_length=50, description="Department code (e.g. CS, ME, ECE)")
    description: Optional[str] = Field(None, description="Detailed department description")
    head_of_department: Optional[str] = Field(None, description="Name of Head of Department")
    status: Optional[str] = Field("active", description="Status: active / inactive")

class DepartmentUpdate(BaseModel):
    """Schema for updating an existing Department."""
    name: Optional[str] = Field(None, min_length=2, max_length=255)
    code: Optional[str] = Field(None, min_length=2, max_length=50)
    description: Optional[str] = None
    head_of_department: Optional[str] = None
    status: Optional[str] = None

class DepartmentResponse(BaseModel):
    """Schema for returning Department information."""
    id: str
    college_id: str
    name: str
    code: str
    description: Optional[str] = None
    head_of_department: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
