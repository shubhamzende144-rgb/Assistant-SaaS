from fastapi import APIRouter

router = APIRouter(prefix="/uploads", tags=["File Uploads"])

@router.post("/")
async def upload_file():
    """Upload document file for RAG ingestion."""
    return {"message": "File uploaded successfully"}
