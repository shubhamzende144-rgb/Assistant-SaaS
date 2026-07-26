import logging
from datetime import datetime, timezone
from typing import Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from database.repositories.user_repository import UserRepository
from database.models import User
from .schemas import LoginRequest, RegisterRequest, Token, UserProfileResponse
from .security import verify_password, create_access_token, create_refresh_token

logger = logging.getLogger(__name__)

class AuthService:
    """Service class encapsulating authentication business logic."""

    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepository(db)

    def authenticate_user(self, login_data: LoginRequest) -> Token:
        """
        Authenticates user credentials, validates active status, updates last_login,
        and generates access & refresh tokens.
        """
        logger.info(f"Authentication request for user email: {login_data.email}")

        # 1 & 2. Find user by email
        user = self.user_repo.get_by_email(login_data.email)
        if not user:
            logger.warning(f"Login failed: No account found for email '{login_data.email}'")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # 3 & 4. Verify password
        if not verify_password(login_data.password, user.password_hash):
            logger.warning(f"Login failed: Invalid password supplied for email '{login_data.email}'")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # 5. Verify user account status
        if user.status != "active":
            logger.warning(f"Login rejected: Account for '{login_data.email}' is '{user.status}'")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive or suspended",
            )

        # 6 & 7. Generate JWT access and refresh tokens
        token_payload = {
            "sub": str(user.id),
            "email": user.email,
            "role": user.role,
            "college_id": str(user.college_id),
        }
        access_token = create_access_token(data=token_payload)
        refresh_token = create_refresh_token(data={"sub": str(user.id), "email": user.email})

        # 8. Update last_login timestamp
        user.last_login = datetime.now(timezone.utc)
        self.db.commit()

        logger.info(f"Login successful for user '{login_data.email}' [User ID: {user.id}]")

        # 9. Return Token response
        return Token(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="Bearer"
        )

    def get_user_profile(self, user: User) -> UserProfileResponse:
        """
        Formats user entity with college details into UserProfileResponse.
        """
        college_name = user.college.name if user.college else None
        college_slug = user.college.slug if user.college else None

        return UserProfileResponse(
            id=str(user.id),
            full_name=user.full_name,
            email=user.email,
            role=user.role,
            college_id=str(user.college_id),
            college_name=college_name,
            college_slug=college_slug,
            email_verified=user.email_verified,
            last_login=user.last_login,
        )

    def register_user(self, register_data: RegisterRequest) -> Optional[Token]:
        """Placeholder method to register a new user account."""
        pass

    def refresh_session_token(self, refresh_token: str) -> Optional[Token]:
        """Placeholder method to refresh an access token."""
        pass
