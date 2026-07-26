from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database.session import get_db
from database.models import User
from .schemas import LoginRequest, RegisterRequest, Token, UserProfileResponse
from .service import AuthService
from .dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=Token, status_code=status.HTTP_200_OK)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate user with email and password credentials.
    Returns access token, refresh token, and token type.
    """
    auth_service = AuthService(db)
    return auth_service.authenticate_user(login_data)

@router.get("/me", response_model=UserProfileResponse, status_code=status.HTTP_200_OK)
def get_me(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Fetch authenticated user's profile and connected college institution details.
    """
    auth_service = AuthService(db)
    return auth_service.get_user_profile(current_user)

@router.post("/register", response_model=Token)
def register(register_data: RegisterRequest, db: Session = Depends(get_db)):
    """Placeholder registration endpoint."""
    pass
