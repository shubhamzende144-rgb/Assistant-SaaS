from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database.session import get_db
from database.models import User
from app.auth.dependencies import get_current_user
from .schemas import ChatAskRequest, ChatAskResponse
from .service import ChatService

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/ask", response_model=ChatAskResponse, status_code=status.HTTP_200_OK)
def ask_question(
    req: ChatAskRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    POST /chat/ask

    Exposes the grounded CampusAI RAG Service through a secure FastAPI REST endpoint.
    Restricted to authenticated users. Multi-tenant scoping (college_id) is strictly extracted from JWT.
    """
    service = ChatService()
    return service.ask(current_user, req)
