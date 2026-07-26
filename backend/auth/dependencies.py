from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from database.session import get_db
from database.models import Student, Admin
from .jwt_handler import decode_access_token

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """Dependency for extracting and validating authenticated user from Bearer JWT."""
    token = credentials.credentials
    payload = decode_access_token(token)
    
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials or token expired",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = payload.get("sub")
    role = payload.get("role")
    college_id = payload.get("college_id")

    if not user_id or not role:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload structure",
        )

    # Query DB based on role
    user_obj = None
    if role == "STUDENT":
        user_obj = db.query(Student).filter(Student.id == user_id, Student.is_active == True).first()
    elif role in ["COLLEGE_ADMIN", "FACULTY", "SUPER_ADMIN"]:
        user_obj = db.query(Admin).filter(Admin.id == user_id, Admin.is_active == True).first()

    if not user_obj:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or account deactivated",
        )

    return {
        "id": user_obj.id,
        "email": user_obj.email,
        "first_name": user_obj.first_name,
        "last_name": user_obj.last_name,
        "college_id": getattr(user_obj, "college_id", college_id),
        "role": role,
        "permissions": payload.get("permissions", []),
        "student_id_number": getattr(user_obj, "student_id_number", None),
        "department": getattr(user_obj, "department", None),
    }


class RequireRole:
    """RBAC Role Security Dependency."""
    def __init__(self, allowed_roles: List[str]):
        self.allowed_roles = allowed_roles

    def __call__(self, current_user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
        if current_user["role"] not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Requires one of roles: {self.allowed_roles}",
            )
        return current_user


class RequirePermission:
    """RBAC Permission Security Dependency."""
    def __init__(self, required_permission: str):
        self.required_permission = required_permission

    def __call__(self, current_user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
        user_permissions = current_user.get("permissions", [])
        if self.required_permission not in user_permissions and current_user["role"] != "SUPER_ADMIN":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Missing required permission: {self.required_permission}",
            )
        return current_user
