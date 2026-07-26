from fastapi import APIRouter

router = APIRouter(prefix="/analytics", tags=["Analytics & Usage"])

@router.get("/summary")
async def get_analytics_summary():
    """Get AI metrics & query usage."""
    return {"metrics": {}}
