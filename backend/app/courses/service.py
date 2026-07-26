import logging
from typing import List, Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from database.repositories.course_repository import CourseRepository
from database.repositories.college_repository import CollegeRepository
from database.repositories.department_repository import DepartmentRepository
from database.models import Course, User
from .schemas import CourseCreate, CourseUpdate, CourseResponse

logger = logging.getLogger(__name__)

class CourseService:
    """Service class encapsulating Course business logic."""

    def __init__(self, db: Session):
        self.db = db
        self.course_repo = CourseRepository(db)
        self.college_repo = CollegeRepository(db)
        self.dept_repo = DepartmentRepository(db)

    def get_courses(
        self, 
        current_user: User, 
        college_id: Optional[str] = None,
        department_id: Optional[str] = None
    ) -> List[CourseResponse]:
        """
        List courses. Multi-tenant scoping ensures users view their college courses
        unless current_user is super_admin.
        """
        target_college_id = college_id
        if current_user.role != "super_admin":
            target_college_id = current_user.college_id

        if target_college_id:
            courses = self.course_repo.list_by_college(target_college_id, department_id=department_id)
        else:
            courses = self.course_repo.get_all()

        return [CourseResponse.model_validate(c) for c in courses]

    def get_course_by_id(self, current_user: User, course_id: str) -> CourseResponse:
        """Fetch single course by ID with multi-tenant access check."""
        course = self.course_repo.get_by_id(course_id)
        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Course with ID '{course_id}' not found"
            )

        if current_user.role != "super_admin" and course.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to courses outside your college institution"
            )

        return CourseResponse.model_validate(course)

    def create_course(self, current_user: User, data: CourseCreate) -> CourseResponse:
        """Create a new course (Admin / Super Admin only)."""
        # Validate college existence
        college = self.college_repo.get_by_id(data.college_id)
        if not college:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"College with ID '{data.college_id}' not found"
            )

        # Validate department existence
        dept = self.dept_repo.get_by_id(data.department_id)
        if not dept:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Department with ID '{data.department_id}' not found"
            )

        if dept.college_id != data.college_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Department '{data.department_id}' does not belong to college '{data.college_id}'"
            )

        # Multi-tenant scoping for regular admins
        if current_user.role != "super_admin" and data.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot create course for a college other than your own"
            )

        # Duplicate code check within the same college
        existing = self.course_repo.get_by_code(data.college_id, data.code)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Course with code '{data.code}' already exists in this college"
            )

        course = self.course_repo.create(data.model_dump())
        logger.info(f"Course '{course.name}' ({course.code}) created for college {course.college_id}")
        return CourseResponse.model_validate(course)

    def update_course(self, current_user: User, course_id: str, data: CourseUpdate) -> CourseResponse:
        """Update existing course attributes (Admin / Super Admin only)."""
        course = self.course_repo.get_by_id(course_id)
        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Course with ID '{course_id}' not found"
            )

        if current_user.role != "super_admin" and course.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot modify course of another college institution"
            )

        update_dict = data.model_dump(exclude_unset=True)

        if "department_id" in update_dict:
            dept = self.dept_repo.get_by_id(update_dict["department_id"])
            if not dept or dept.college_id != course.college_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Department '{update_dict['department_id']}' is invalid for this college"
                )

        if "code" in update_dict and update_dict["code"] != course.code:
            existing = self.course_repo.get_by_code(course.college_id, update_dict["code"])
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Course with code '{update_dict['code']}' already exists in this college"
                )

        updated_course = self.course_repo.update(course, update_dict)
        logger.info(f"Course '{updated_course.id}' updated by user {current_user.id}")
        return CourseResponse.model_validate(updated_course)

    def delete_course(self, current_user: User, course_id: str) -> None:
        """Delete a course (Admin / Super Admin only)."""
        course = self.course_repo.get_by_id(course_id)
        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Course with ID '{course_id}' not found"
            )

        if current_user.role != "super_admin" and course.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot delete course of another college institution"
            )

        self.course_repo.delete(course_id)
        logger.info(f"Course '{course_id}' deleted by user {current_user.id}")
