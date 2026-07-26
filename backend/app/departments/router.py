from typing import List, Optional
from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database.session import get_db
from database.models import User
from app.auth.dependencies import get_current_user
from .schemas import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from .service import DepartmentService

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.get("", response_model=List[DepartmentResponse], status_code=status.HTTP_200_OK)
def list_departments(
    college_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get list of departments.
    Available to Students, Admins, and Super Admins.
    """
    service = DepartmentService(db)
    return service.get_departments(current_user, college_id=college_id)

@router.get("/{id}", response_model=DepartmentResponse, status_code=status.HTTP_200_OK)
def get_department(
    id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get a single department by ID.
    Available to Students, Admins, and Super Admins.
    """
    service = DepartmentService(db)
    return service.get_department_by_id(current_user, department_id=id)

@router.post("", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(
    data: DepartmentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new department.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may create departments"
        )
    service = DepartmentService(db)
    return service.create_department(current_user, data)

@router.put("/{id}", response_model=DepartmentResponse, status_code=status.HTTP_200_OK)
def update_department(
    id: str,
    data: DepartmentUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update an existing department by ID.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may update departments"
        )
    service = DepartmentService(db)
    return service.update_department(current_user, department_id=id, data=data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_department(
    id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a department by ID.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may delete departments"
        )
    service = DepartmentService(db)
    service.delete_department(current_user, department_id=id)
    return None
