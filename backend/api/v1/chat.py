from fastapi import APIRouter

router = APIRouter(prefix="/chat", tags=["RAG Chat"])

@router.post("/message")
async def send_chat_message():
    """Send student question to RAG pipeline."""
    return {"reply": "RAG answer stub", "citations": []}
