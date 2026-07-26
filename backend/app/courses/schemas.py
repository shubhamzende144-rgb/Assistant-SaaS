from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class CourseCreate(BaseModel):
    """Schema for creating a new Course."""
    college_id: str = Field(..., description="Target college institution ID")
    department_id: str = Field(..., description="Parent department ID")
    name: str = Field(..., min_length=2, max_length=255, description="Full course name (e.g. B.Tech Computer Science)")
    code: str = Field(..., min_length=2, max_length=50, description="Unique course code per college (e.g. CS301)")
    duration_years: Optional[int] = Field(4, ge=1, le=10, description="Course duration in years")
    description: Optional[str] = Field(None, description="Course outline description")
    status: Optional[str] = Field("active", description="Status: active / inactive")

class CourseUpdate(BaseModel):
    """Schema for updating an existing Course."""
    department_id: Optional[str] = None
    name: Optional[str] = Field(None, min_length=2, max_length=255)
    code: Optional[str] = Field(None, min_length=2, max_length=50)
    duration_years: Optional[int] = Field(None, ge=1, le=10)
    description: Optional[str] = None
    status: Optional[str] = None

class CourseResponse(BaseModel):
    """Schema for returning Course information."""
    id: str
    college_id: str
    department_id: str
    name: str
    code: str
    duration_years: int
    description: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
