from .utils import hash_password, verify_password
from .jwt_handler import (
    create_access_token, decode_access_token, create_refresh_token,
    verify_refresh_token, revoke_refresh_token
)
from .schemas import (
    LoginRequest, StudentRegisterRequest, AdminRegisterRequest,
    RefreshTokenRequest, ForgotPasswordRequest, ResetPasswordRequest,
    TokenResponse, UserProfileResponse, MessageResponse
)
from .dependencies import get_current_user, RequireRole, RequirePermission

__all__ = [
    "hash_password",
    "verify_password",
    "create_access_token",
    "decode_access_token",
    "create_refresh_token",
    "verify_refresh_token",
    "revoke_refresh_token",
    "LoginRequest",
    "StudentRegisterRequest",
    "AdminRegisterRequest",
    "RefreshTokenRequest",
    "ForgotPasswordRequest",
    "ResetPasswordRequest",
    "TokenResponse",
    "UserProfileResponse",
    "MessageResponse",
    "get_current_user",
    "RequireRole",
    "RequirePermission",
]
