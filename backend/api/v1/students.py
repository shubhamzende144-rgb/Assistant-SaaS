from fastapi import APIRouter

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/")
async def list_students():
    """List college students (College Admin access required)."""
    return {"students": []}

@router.get("/me")
async def get_current_student_profile():
    """Get logged in student profile."""
    return {"profile": {}}
