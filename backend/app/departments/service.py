import logging
from typing import List, Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from database.repositories.department_repository import DepartmentRepository
from database.repositories.college_repository import CollegeRepository
from database.models import Department, User
from .schemas import DepartmentCreate, DepartmentUpdate, DepartmentResponse

logger = logging.getLogger(__name__)

class DepartmentService:
    """Service class encapsulating Department business logic."""

    def __init__(self, db: Session):
        self.db = db
        self.dept_repo = DepartmentRepository(db)
        self.college_repo = CollegeRepository(db)

    def get_departments(self, current_user: User, college_id: Optional[str] = None) -> List[DepartmentResponse]:
        """
        List departments. Multi-tenant scoping ensures users view their college departments
        unless current_user is super_admin.
        """
        target_college_id = college_id
        if current_user.role != "super_admin":
            target_college_id = current_user.college_id

        if target_college_id:
            departments = self.dept_repo.list_by_college(target_college_id)
        else:
            departments = self.dept_repo.get_all()

        return [DepartmentResponse.model_validate(d) for d in departments]

    def get_department_by_id(self, current_user: User, department_id: str) -> DepartmentResponse:
        """Fetch single department by ID with multi-tenant access check."""
        dept = self.dept_repo.get_by_id(department_id)
        if not dept:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Department with ID '{department_id}' not found"
            )

        if current_user.role != "super_admin" and dept.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to departments outside your college institution"
            )

        return DepartmentResponse.model_validate(dept)

    def create_department(self, current_user: User, data: DepartmentCreate) -> DepartmentResponse:
        """Create a new department for college (Admin / Super Admin only)."""
        # Validate college existence
        college = self.college_repo.get_by_id(data.college_id)
        if not college:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"College with ID '{data.college_id}' not found"
            )

        # Multi-tenant scoping for regular admins
        if current_user.role != "super_admin" and data.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot create department for a college other than your own"
            )

        # Duplicate code check
        existing = self.dept_repo.get_by_code(data.college_id, data.code)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Department with code '{data.code}' already exists in this college"
            )

        dept = self.dept_repo.create(data.model_dump())
        logger.info(f"Department '{dept.name}' ({dept.code}) created for college {dept.college_id}")
        return DepartmentResponse.model_validate(dept)

    def update_department(self, current_user: User, department_id: str, data: DepartmentUpdate) -> DepartmentResponse:
        """Update existing department attributes (Admin / Super Admin only)."""
        dept = self.dept_repo.get_by_id(department_id)
        if not dept:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Department with ID '{department_id}' not found"
            )

        if current_user.role != "super_admin" and dept.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot modify department of another college institution"
            )

        update_dict = data.model_dump(exclude_unset=True)
        if "code" in update_dict and update_dict["code"] != dept.code:
            existing = self.dept_repo.get_by_code(dept.college_id, update_dict["code"])
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Department with code '{update_dict['code']}' already exists in this college"
                )

        updated_dept = self.dept_repo.update(dept, update_dict)
        logger.info(f"Department '{updated_dept.id}' updated by user {current_user.id}")
        return DepartmentResponse.model_validate(updated_dept)

    def delete_department(self, current_user: User, department_id: str) -> None:
        """Delete a department (Admin / Super Admin only)."""
        dept = self.dept_repo.get_by_id(department_id)
        if not dept:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Department with ID '{department_id}' not found"
            )

        if current_user.role != "super_admin" and dept.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot delete department of another college institution"
            )

        self.dept_repo.delete(department_id)
        logger.info(f"Department '{department_id}' deleted by user {current_user.id}")
