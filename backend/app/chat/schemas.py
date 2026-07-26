from pydantic import BaseModel, Field
from typing import List
from app.llm.schemas import Citation

class ChatAskRequest(BaseModel):
    """Schema for Chat Ask API request."""
    question: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="User natural language question (max 1000 chars)"
    )

class ChatAskResponse(BaseModel):
    """Schema for Chat Ask API response."""
    answer: str = Field(..., description="Grounded AI answer text")
    citations: List[Citation] = Field(default_factory=list, description="List of document citations")
    retrieved_chunks: int = Field(..., description="Number of retrieved chunks used for context")
    processing_time: float = Field(..., description="Total processing time in seconds")
