from pydantic import BaseModel, Field
from typing import Optional, List

class SearchResult(BaseModel):
    """Schema for an individual semantic vector search match."""
    chunk_id: str = Field(..., description="Unique document chunk ID")
    document_id: str = Field(..., description="Parent document ID")
    title: str = Field(..., description="Document title")
    text: str = Field(..., description="Chunk text content")
    similarity_score: float = Field(..., description="Cosine similarity score (0.0 to 1.0)")
    chunk_index: int = Field(..., description="0-indexed chunk position in document")
    department_id: Optional[str] = Field(None, description="Department ID if applicable")

class RetrievalResponse(BaseModel):
    """Schema for semantic retrieval query response payload."""
    query: str = Field(..., description="Original user search query string")
    college_id: str = Field(..., description="Target college institution ID")
    total_results: int = Field(..., description="Total matching chunks returned")
    results: List[SearchResult] = Field(default_factory=list, description="Ordered list of top semantic search matches")
