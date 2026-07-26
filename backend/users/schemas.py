from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserBaseSchema(BaseModel):
    college_id: str
    full_name: str = Field(..., min_length=2, max_length=255)
    email: EmailStr
    role: str = Field("student", description="student, college_admin, super_admin, etc.")
    status: str = Field("active", description="active, inactive, suspended")
    email_verified: bool = False

class UserCreateSchema(UserBaseSchema):
    password: str = Field(..., min_length=8)

class UserUpdateSchema(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[str] = None
    status: Optional[str] = None
    email_verified: Optional[bool] = None
    password: Optional[str] = None

class UserResponseSchema(UserBaseSchema):
    id: str
    last_login: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
