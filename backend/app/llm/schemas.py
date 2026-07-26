from pydantic import BaseModel, Field
from typing import List, Optional
from app.retrieval.schemas import SearchResult

class Citation(BaseModel):
    """Schema representing a document source citation."""
    document_id: str = Field(..., description="Parent document ID")
    title: str = Field(..., description="Document title")
    chunk_id: str = Field(..., description="Unique chunk ID")

class RAGResponse(BaseModel):
    """Schema representing complete grounded RAG answer response."""
    answer: str = Field(..., description="Grounded AI answer text")
    citations: List[Citation] = Field(default_factory=list, description="Unique document citations")
    retrieved_chunks: List[SearchResult] = Field(default_factory=list, description="Top retrieved document chunks")
    processing_time: float = Field(..., description="Total processing time in seconds")
