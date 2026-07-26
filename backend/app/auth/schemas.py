from pydantic import BaseModel, EmailStr
from typing import Optional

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
