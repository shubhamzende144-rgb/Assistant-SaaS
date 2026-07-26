from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database.session import get_db
from .schemas import LoginRequest, RegisterRequest, Token
from .service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=Token, status_code=status.HTTP_200_OK)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate user with email and password credentials.
    Returns access token, refresh token, and token type.
    """
    auth_service = AuthService(db)
    return auth_service.authenticate_user(login_data)

@router.post("/register", response_model=Token)
def register(register_data: RegisterRequest, db: Session = Depends(get_db)):
    """Placeholder registration endpoint."""
    pass

@router.get("/me")
def get_me(db: Session = Depends(get_db)):
    """Placeholder endpoint to fetch current authenticated user profile."""
    pass
