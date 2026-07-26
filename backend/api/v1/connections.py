from fastapi import APIRouter

router = APIRouter(prefix="/connections", tags=["Student Connections"])

@router.get("/")
async def list_student_connections():
    """List connected institutional accounts for student."""
    return {"connections": []}
