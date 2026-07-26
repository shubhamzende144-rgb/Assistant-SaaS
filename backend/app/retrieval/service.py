import time
import logging
from typing import List, Optional
from app.processing.embedder import EmbeddingService, EmbeddingGenerationError
from app.vectorstore.chroma_service import ChromaService, ChromaStoreError
from .schemas import SearchResult, RetrievalResponse

logger = logging.getLogger(__name__)

class RetrievalService:
    """
    Service class encapsulating semantic vector search operations against ChromaDB.
    Reuses existing singleton EmbeddingService and ChromaService.
    """

    def __init__(self):
        self.embedder = EmbeddingService.get_instance()
        self.chroma = ChromaService.get_instance()

    def search(
        self,
        query: str,
        college_id: str,
        department_id: Optional[str] = None,
        top_k: int = 5
    ) -> RetrievalResponse:
        """
        Executes semantic vector retrieval for a query string.

        Args:
            query (str): User natural language search query.
            college_id (str): Target college ID for multi-tenant isolation.
            department_id (Optional[str]): Department ID for scoped filtering (includes dept + college-wide).
            top_k (int): Number of top matches to return (default 5).

        Returns:
            RetrievalResponse: Structured response containing list of SearchResult matches.
        """
        if not query or not query.strip():
            logger.warning("Empty query string provided to RetrievalService.search. Returning empty response.")
            return RetrievalResponse(
                query="",
                college_id=college_id,
                total_results=0,
                results=[]
            )

        clean_query = query.strip()
        start_time = time.time()

        # 1. Generate Query Vector Embedding (reuses singleton model in memory)
        query_embedding = self.embedder.generate_embedding(clean_query)

        # 2. Query ChromaDB Vector Store
        raw_results = self.chroma.query_vectors(
            query_embedding=query_embedding,
            college_id=college_id,
            department_id=department_id,
            top_k=top_k
        )

        search_results: List[SearchResult] = []

        if raw_results and raw_results.get("ids") and len(raw_results["ids"][0]) > 0:
            ids = raw_results["ids"][0]
            documents = raw_results.get("documents", [[]])[0]
            metadatas = raw_results.get("metadatas", [[]])[0]
            distances = raw_results.get("distances", [[]])[0]

            for idx in range(len(ids)):
                chunk_id = ids[idx]
                doc_text = documents[idx] if idx < len(documents) else ""
                meta = metadatas[idx] if idx < len(metadatas) else {}
                dist = distances[idx] if idx < len(distances) else 1.0

                # Convert Cosine Distance to Similarity Score (1.0 - distance)
                similarity_score = max(0.0, round(1.0 - float(dist), 4))

                dept_val = meta.get("department_id")
                dept_id_clean = dept_val if dept_val != "" else None

                search_results.append(
                    SearchResult(
                        chunk_id=chunk_id,
                        document_id=meta.get("document_id", ""),
                        title=meta.get("title", "Untitled Document"),
                        text=doc_text,
                        similarity_score=similarity_score,
                        chunk_index=int(meta.get("chunk_index", 0)),
                        department_id=dept_id_clean
                    )
                )

        elapsed_time = time.time() - start_time
        num_results = len(search_results)
        avg_score = (
            round(sum(r.similarity_score for r in search_results) / num_results, 4)
            if num_results > 0 else 0.0
        )

        logger.info(
            f"Semantic Retrieval: Query Length: {len(clean_query)} chars | "
            f"College ID: '{college_id}' | Department ID: '{department_id or 'None'}' | "
            f"Results Returned: {num_results} | Avg Similarity: {avg_score} | "
            f"Processing Time: {elapsed_time:.3f}s"
        )

        return RetrievalResponse(
            query=clean_query,
            college_id=college_id,
            total_results=num_results,
            results=search_results
        )
