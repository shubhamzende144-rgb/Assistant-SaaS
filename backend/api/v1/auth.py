from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login")
async def login():
    """Login endpoint for Students, Admins, and Super Admins."""
    return {"message": "Auth API endpoint stub"}

@router.post("/refresh")
async def refresh_token():
    """Refresh JWT access token."""
    return {"message": "Refresh token API endpoint stub"}
