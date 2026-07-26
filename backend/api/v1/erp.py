from fastapi import APIRouter

router = APIRouter(prefix="/erp", tags=["ERP System Interface"])

@router.get("/attendance")
async def get_erp_attendance():
    """Fetch attendance from College ERP."""
    return {"attendance": {}}
