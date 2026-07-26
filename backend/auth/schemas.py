from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    portal_type: str = Field('STUDENT', description="STUDENT, COLLEGE_ADMIN, or SUPER_ADMIN")

class StudentRegisterRequest(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str = Field(..., min_length=6)
    student_id_number: str
    college_id: str
    department: Optional[str] = None
    enrollment_year: Optional[int] = None
    semester: Optional[int] = None

class AdminRegisterRequest(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str = Field(..., min_length=6)
    college_id: str
    department: Optional[str] = None

class RefreshTokenRequest(BaseModel):
    refresh_token: str

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(..., min_length=6)

class UserProfileResponse(BaseModel):
    id: str
    email: str
    first_name: str
    last_name: str
    college_id: str
    role: str
    permissions: List[str] = []
    student_id_number: Optional[str] = None
    department: Optional[str] = None

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user_profile: UserProfileResponse

class MessageResponse(BaseModel):
    message: str
    detail: Optional[str] = None
