from fastapi import APIRouter

router = APIRouter(prefix="/settings", tags=["College Settings"])

@router.get("/")
async def get_college_settings():
    """Get settings for current college workspace."""
    return {"settings": {}}
