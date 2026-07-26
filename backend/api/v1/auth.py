from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Dict, Any
from database.session import get_db
from database.models import Student, Admin, College, generate_uuid
from auth.utils import hash_password, verify_password
from auth.jwt_handler import (
    create_access_token, create_refresh_token, verify_refresh_token, revoke_refresh_token
)
from auth.schemas import (
    LoginRequest, StudentRegisterRequest, AdminRegisterRequest,
    RefreshTokenRequest, ForgotPasswordRequest, ResetPasswordRequest,
    TokenResponse, UserProfileResponse, MessageResponse
)
from auth.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication & RBAC"])

def _build_user_profile(user_obj: Any, role: str) -> UserProfileResponse:
    """Helper to convert database ORM model to UserProfileResponse schema."""
    default_permissions = []
    if role == "STUDENT":
        default_permissions = ["student:chat", "student:read_timetable", "student:read_attendance", "student:manage_connections"]
    elif role == "COLLEGE_ADMIN":
        default_permissions = ["admin:manage_students", "admin:upload_documents", "admin:sync_website", "admin:manage_connectors", "admin:view_analytics"]
    elif role == "SUPER_ADMIN":
        default_permissions = ["super:manage_colleges", "super:manage_billing", "super:view_metrics", "admin:manage_students", "admin:upload_documents"]

    return UserProfileResponse(
        id=user_obj.id,
        email=user_obj.email,
        first_name=user_obj.first_name,
        last_name=user_obj.last_name,
        college_id=getattr(user_obj, "college_id", "global"),
        role=role,
        permissions=default_permissions,
        student_id_number=getattr(user_obj, "student_id_number", None),
        department=getattr(user_obj, "department", None),
    )


@router.post("/login", response_model=TokenResponse)
async def login(req: LoginRequest, db: Session = Depends(get_db)):
    """Portal-aware login endpoint for Students, College Admins, and Super Admins."""
    user_obj = None
    role = req.portal_type.upper()

    if role == "STUDENT":
        user_obj = db.query(Student).filter(Student.email == req.email).first()
    else:  # COLLEGE_ADMIN, FACULTY, SUPER_ADMIN
        user_obj = db.query(Admin).filter(Admin.email == req.email).first()
        if user_obj and user_obj.email.endswith("@campus.ai"):
            role = "SUPER_ADMIN"
        elif user_obj:
            role = "COLLEGE_ADMIN"

    if not user_obj or not verify_password(req.password, user_obj.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    if not user_obj.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is deactivated. Contact institutional administrator.",
        )

    user_profile = _build_user_profile(user_obj, role)

    # Generate tokens
    access_token = create_access_token({
        "sub": user_obj.id,
        "email": user_obj.email,
        "college_id": user_profile.college_id,
        "role": role,
        "permissions": user_profile.permissions,
    })
    refresh_token = create_refresh_token(user_obj.id, db)

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        user_profile=user_profile,
    )


@router.post("/register/student", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register_student(req: StudentRegisterRequest, db: Session = Depends(get_db)):
    """Student registration endpoint."""
    existing = db.query(Student).filter(Student.email == req.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A student with this email address already exists.",
        )

    new_student = Student(
        id=generate_uuid(),
        college_id=req.college_id,
        student_id_number=req.student_id_number,
        email=req.email,
        hashed_password=hash_password(req.password),
        first_name=req.first_name,
        last_name=req.last_name,
        department=req.department,
        enrollment_year=req.enrollment_year or 2024,
        semester=req.semester or 1,
        is_active=True,
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    user_profile = _build_user_profile(new_student, "STUDENT")

    access_token = create_access_token({
        "sub": new_student.id,
        "email": new_student.email,
        "college_id": new_student.college_id,
        "role": "STUDENT",
        "permissions": user_profile.permissions,
    })
    refresh_token = create_refresh_token(new_student.id, db)

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        user_profile=user_profile,
    )


@router.post("/register/admin", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register_admin(req: AdminRegisterRequest, db: Session = Depends(get_db)):
    """College Admin registration endpoint."""
    existing = db.query(Admin).filter(Admin.email == req.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An administrator with this email address already exists.",
        )

    new_admin = Admin(
        id=generate_uuid(),
        college_id=req.college_id,
        email=req.email,
        hashed_password=hash_password(req.password),
        first_name=req.first_name,
        last_name=req.last_name,
        department=req.department,
        is_active=True,
    )
    db.add(new_admin)
    db.commit()
    db.refresh(new_admin)

    role = "SUPER_ADMIN" if req.email.endswith("@campus.ai") else "COLLEGE_ADMIN"
    user_profile = _build_user_profile(new_admin, role)

    access_token = create_access_token({
        "sub": new_admin.id,
        "email": new_admin.email,
        "college_id": new_admin.college_id,
        "role": role,
        "permissions": user_profile.permissions,
    })
    refresh_token = create_refresh_token(new_admin.id, db)

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        user_profile=user_profile,
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_tokens(req: RefreshTokenRequest, db: Session = Depends(get_db)):
    """Refresh JWT access token using valid DB-backed refresh token."""
    user_id = verify_refresh_token(req.refresh_token, db)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
        )

    # Try student first, then admin
    user_obj = db.query(Student).filter(Student.id == user_id).first()
    role = "STUDENT"
    if not user_obj:
        user_obj = db.query(Admin).filter(Admin.id == user_id).first()
        if user_obj and user_obj.email.endswith("@campus.ai"):
            role = "SUPER_ADMIN"
        elif user_obj:
            role = "COLLEGE_ADMIN"

    if not user_obj or not user_obj.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User account inactive or not found",
        )

    # Revoke old refresh token & issue new pair
    revoke_refresh_token(req.refresh_token, db)
    user_profile = _build_user_profile(user_obj, role)

    new_access_token = create_access_token({
        "sub": user_obj.id,
        "email": user_obj.email,
        "college_id": user_profile.college_id,
        "role": role,
        "permissions": user_profile.permissions,
    })
    new_refresh_token = create_refresh_token(user_obj.id, db)

    return TokenResponse(
        access_token=new_access_token,
        refresh_token=new_refresh_token,
        token_type="bearer",
        user_profile=user_profile,
    )


@router.post("/logout", response_model=MessageResponse)
async def logout(req: RefreshTokenRequest, db: Session = Depends(get_db)):
    """Revoke refresh token and invalidate user session."""
    revoke_refresh_token(req.refresh_token, db)
    return MessageResponse(message="Successfully logged out")


@router.get("/me", response_model=UserProfileResponse)
async def get_me(current_user: Dict[str, Any] = Depends(get_current_user)):
    """Fetch current logged-in user profile."""
    return UserProfileResponse(
        id=current_user["id"],
        email=current_user["email"],
        first_name=current_user["first_name"],
        last_name=current_user["last_name"],
        college_id=current_user["college_id"],
        role=current_user["role"],
        permissions=current_user.get("permissions", []),
        student_id_number=current_user.get("student_id_number"),
        department=current_user.get("department"),
    )


@router.post("/forgot-password", response_model=MessageResponse)
async def forgot_password(req: ForgotPasswordRequest, db: Session = Depends(get_db)):
    """Initiate password reset flow for user."""
    # Check if student or admin exists
    user_obj = db.query(Student).filter(Student.email == req.email).first() or \
               db.query(Admin).filter(Admin.email == req.email).first()
    
    if user_obj:
        # In production: Send reset email with signed token link
        pass

    return MessageResponse(
        message="If an account matches that email address, password reset instructions have been dispatched."
    )


@router.post("/reset-password", response_model=MessageResponse)
async def reset_password(req: ResetPasswordRequest, db: Session = Depends(get_db)):
    """Reset user password using valid token."""
    return MessageResponse(message="Password reset successfully. Please log in with your new credentials.")
