from typing import List, Optional
from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database.session import get_db
from database.models import User
from app.auth.dependencies import get_current_user
from .schemas import CourseCreate, CourseUpdate, CourseResponse
from .service import CourseService

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.get("", response_model=List[CourseResponse], status_code=status.HTTP_200_OK)
def list_courses(
    college_id: Optional[str] = None,
    department_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get list of courses.
    Available to Students, Admins, and Super Admins.
    """
    service = CourseService(db)
    return service.get_courses(current_user, college_id=college_id, department_id=department_id)

@router.get("/{id}", response_model=CourseResponse, status_code=status.HTTP_200_OK)
def get_course(
    id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get a single course by ID.
    Available to Students, Admins, and Super Admins.
    """
    service = CourseService(db)
    return service.get_course_by_id(current_user, course_id=id)

@router.post("", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(
    data: CourseCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new course.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may create courses"
        )
    service = CourseService(db)
    return service.create_course(current_user, data)

@router.put("/{id}", response_model=CourseResponse, status_code=status.HTTP_200_OK)
def update_course(
    id: str,
    data: CourseUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update an existing course by ID.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may update courses"
        )
    service = CourseService(db)
    return service.update_course(current_user, course_id=id, data=data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(
    id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a course by ID.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may delete courses"
        )
    service = CourseService(db)
    service.delete_course(current_user, course_id=id)
    return None
