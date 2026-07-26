from fastapi import APIRouter

router = APIRouter(prefix="/admins", tags=["College Admins"])

@router.get("/")
async def list_admins():
    """List administrators for a college."""
    return {"admins": []}
