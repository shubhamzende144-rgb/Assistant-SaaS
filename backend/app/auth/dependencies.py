from typing import Optional
from fastapi import Depends
from sqlalchemy.orm import Session
from database.session import get_db

def get_current_user(db: Session = Depends(get_db)):
    """Placeholder dependency to extract current authenticated user."""
    pass

def get_current_active_user(current_user = Depends(get_current_user)):
    """Placeholder dependency to verify current user is active."""
    pass

def require_role(role: str):
    """Placeholder dependency factory for Role-Based Access Control (RBAC)."""
    def role_checker(current_user = Depends(get_current_user)):
        pass
    return role_checker
