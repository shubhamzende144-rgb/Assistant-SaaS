from pydantic import BaseModel, ConfigDict, EmailStr, HttpUrl, Field
from datetime import datetime
from typing import Optional

class CollegeBaseSchema(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)
    slug: str = Field(..., min_length=2, max_length=100)
    website: Optional[str] = None
    official_email: Optional[EmailStr] = None
    phone: Optional[str] = None
    logo_url: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    timezone: Optional[str] = "UTC"
    status: str = Field("active", description="active or inactive")

class CollegeCreateSchema(CollegeBaseSchema):
    pass

class CollegeUpdateSchema(BaseModel):
    name: Optional[str] = None
    website: Optional[str] = None
    official_email: Optional[EmailStr] = None
    phone: Optional[str] = None
    logo_url: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    timezone: Optional[str] = None
    status: Optional[str] = None

class CollegeResponseSchema(CollegeBaseSchema):
    id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
