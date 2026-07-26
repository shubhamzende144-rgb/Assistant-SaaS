from pydantic import BaseModel, EmailStr
from typing import Optional

class LoginRequest(BaseModel):
    """Placeholder schema for user login credentials."""
    email: EmailStr
    password: str

class RegisterRequest(BaseModel):
    """Placeholder schema for user registration."""
    college_id: str
    full_name: str
    email: EmailStr
    password: str

class Token(BaseModel):
    """Placeholder schema for JWT token response."""
    access_token: str
    token_type: str = "bearer"
    expires_in: int

class TokenData(BaseModel):
    """Placeholder schema for decoded token payload."""
    user_id: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
