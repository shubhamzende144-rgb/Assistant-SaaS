from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.session import get_db
from .schemas import LoginRequest, RegisterRequest, Token

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """Placeholder login endpoint."""
    pass

@router.post("/register", response_model=Token)
def register(register_data: RegisterRequest, db: Session = Depends(get_db)):
    """Placeholder registration endpoint."""
    pass

@router.get("/me")
def get_me(db: Session = Depends(get_db)):
    """Placeholder endpoint to fetch current authenticated user profile."""
    pass
