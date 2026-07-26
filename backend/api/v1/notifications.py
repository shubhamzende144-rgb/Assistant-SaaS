from fastapi import APIRouter

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.get("/")
async def list_notifications():
    """List notifications for current user."""
    return {"notifications": []}
