from fastapi import APIRouter

router = APIRouter(prefix="/documents", tags=["Documents RAG"])

@router.get("/")
async def list_documents():
    """List indexed documents for current college."""
    return {"documents": []}
