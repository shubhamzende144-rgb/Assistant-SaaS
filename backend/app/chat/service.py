import time
import logging
from typing import Optional
from fastapi import HTTPException, status
from database.models import User
from app.llm.service import RAGService
from app.llm.provider import BaseLLMProvider
from .schemas import ChatAskRequest, ChatAskResponse
from .rate_limiter import global_rate_limiter

logger = logging.getLogger(__name__)

class ChatService:
    """Service class encapsulating Chat API request handling, validation, rate limiting, and RAG execution."""

    def __init__(self, rag_service: Optional[RAGService] = None):
        self.rag_service = rag_service or RAGService()

    def ask(self, current_user: User, req: ChatAskRequest) -> ChatAskResponse:
        """
        Processes an authenticated chat question through rate limiting, validation, and RAGService.

        Args:
            current_user (User): Authenticated user object loaded from JWT.
            req (ChatAskRequest): Request payload containing question text.

        Returns:
            ChatAskResponse: Grounded AI answer response payload.
        """
        start_time = time.time()

        # 1. Rate Limiting Check (30 req / min per user_id)
        global_rate_limiter.check_rate_limit(current_user.id)

        # 2. Input Validation
        if not req.question or not req.question.strip():
            logger.warning(f"Rejected empty question request from user '{current_user.id}'.")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Question string cannot be empty or whitespace only"
            )

        if len(req.question) > 1000:
            logger.warning(f"Rejected long question ({len(req.question)} chars) from user '{current_user.id}'.")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Question length ({len(req.question)} chars) exceeds maximum allowed limit of 1000 characters"
            )

        # 3. Extract Multi-Tenant Scope from Authenticated User
        college_id = current_user.college_id
        department_id = getattr(current_user, "department", None)

        # 4. Execute RAG Pipeline
        rag_response = self.rag_service.answer_question(
            question=req.question.strip(),
            college_id=college_id,
            department_id=department_id
        )

        elapsed_time = time.time() - start_time

        logger.info(
            f"Chat API Request Success: User ID: '{current_user.id}' | "
            f"College ID: '{college_id}' | "
            f"Retrieved Chunks: {len(rag_response.retrieved_chunks)} | "
            f"Processing Time: {elapsed_time:.3f}s | Status: 200 OK"
        )

        return ChatAskResponse(
            answer=rag_response.answer,
            citations=rag_response.citations,
            retrieved_chunks=len(rag_response.retrieved_chunks),
            processing_time=round(elapsed_time, 4)
        )
