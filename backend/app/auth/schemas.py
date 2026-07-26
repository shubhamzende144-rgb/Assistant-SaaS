from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class LoginRequest(BaseModel):
    """Schema for user login credentials request."""
    email: EmailStr
    password: str

class RegisterRequest(BaseModel):
    """Placeholder schema for user registration."""
    college_id: str
    full_name: str
    email: EmailStr
    password: str

class Token(BaseModel):
    """Schema for JWT token authentication response."""
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"

class TokenData(BaseModel):
    """Schema for decoded token payload data."""
    user_id: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    college_id: Optional[str] = None

class UserProfileResponse(BaseModel):
    """Schema for current authenticated user profile response."""
    id: str
    full_name: str
    email: EmailStr
    role: str
    college_id: str
    college_name: Optional[str] = None
    college_slug: Optional[str] = None
    email_verified: bool
    last_login: Optional[datetime] = None

    class Config:
        from_attributes = True
