import os
import time
import logging
from typing import List, Optional, Dict, Any
from app.retrieval.service import RetrievalService
from app.retrieval.schemas import SearchResult
from .provider import BaseLLMProvider, OpenAILLMProvider, MockLLMProvider, LLMProviderError
from .schemas import RAGResponse, Citation

logger = logging.getLogger(__name__)

FALLBACK_UNAVAILABLE_MESSAGE = "I'm sorry, I couldn't find relevant information in your campus documents."

class RAGService:
    """
    Service class encapsulating the full RAG pipeline:
    1. Semantic vector retrieval via RetrievalService
    2. Context construction
    3. Grounded answer generation via LLM Provider (OpenAI / Mock fallback)
    4. Structured citation tracking
    """

    def __init__(self, provider: Optional[BaseLLMProvider] = None):
        self.retrieval_service = RetrievalService()
        
        if provider:
            self.provider = provider
        else:
            # Default to OpenAILLMProvider if OPENAI_API_KEY exists, else MockLLMProvider for offline testing
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key:
                self.provider = OpenAILLMProvider(api_key=api_key)
            else:
                logger.warning("OPENAI_API_KEY not found in environment. Initializing RAGService with MockLLMProvider.")
                self.provider = MockLLMProvider()

    def answer_question(
        self,
        question: str,
        college_id: str,
        department_id: Optional[str] = None
    ) -> RAGResponse:
        """
        Processes a single natural language question through the RAG pipeline.

        Args:
            question (str): User natural language question.
            college_id (str): Target college ID for multi-tenant isolation.
            department_id (Optional[str]): Target department ID if applicable.

        Returns:
            RAGResponse: Grounded answer response with citations, chunks, and timing metrics.
        """
        total_start_time = time.time()

        # 1. Validate Question
        if not question or not question.strip():
            logger.warning("Empty question provided to RAGService. Returning fallback response.")
            return RAGResponse(
                answer=FALLBACK_UNAVAILABLE_MESSAGE,
                citations=[],
                retrieved_chunks=[],
                processing_time=round(time.time() - total_start_time, 4)
            )

        clean_question = question.strip()

        # 2. Semantic Retrieval (Top 5 chunks)
        retrieval_start = time.time()
        retrieval_res = self.retrieval_service.search(
            query=clean_question,
            college_id=college_id,
            department_id=department_id,
            top_k=5
        )
        retrieval_time = time.time() - retrieval_start
        retrieved_chunks = retrieval_res.results

        # 3. Check for Empty Results Fallback
        if not retrieved_chunks or retrieval_res.total_results == 0:
            total_time = time.time() - total_start_time
            logger.info(
                f"RAG Pipeline: No relevant chunks found for question in college '{college_id}'. "
                f"Retrieval Time: {retrieval_time:.3f}s | Total Time: {total_time:.3f}s"
            )
            return RAGResponse(
                answer=FALLBACK_UNAVAILABLE_MESSAGE,
                citations=[],
                retrieved_chunks=[],
                processing_time=round(total_time, 4)
            )

        # 4. Build Context String from Chunks in Ranked Order
        context_blocks = []
        for idx, chunk in enumerate(retrieved_chunks, 1):
            context_blocks.append(
                f"[Document: {chunk.title}] (Chunk #{chunk.chunk_index}, ID: {chunk.chunk_id}):\n{chunk.text}"
            )

        combined_context = "\n\n---\n\n".join(context_blocks)

        # 5. Extract Unique Citations
        citations_map: Dict[str, Citation] = {}
        for chunk in retrieved_chunks:
            if chunk.document_id not in citations_map:
                citations_map[chunk.document_id] = Citation(
                    document_id=chunk.document_id,
                    title=chunk.title,
                    chunk_id=chunk.chunk_id
                )
        citations_list = list(citations_map.values())

        # 6. Send Context + Question to LLM Provider
        llm_start = time.time()
        try:
            answer_text = self.provider.generate_answer(question=clean_question, context=combined_context)
        except LLMProviderError as e:
            logger.error(f"LLM Provider execution failed: {e}")
            answer_text = FALLBACK_UNAVAILABLE_MESSAGE
        except Exception as e:
            logger.error(f"Unexpected error during LLM generation: {e}")
            answer_text = FALLBACK_UNAVAILABLE_MESSAGE

        llm_time = time.time() - llm_start
        total_time = time.time() - total_start_time

        logger.info(
            f"RAG Pipeline Complete: College ID: '{college_id}' | "
            f"Retrieved Chunks: {len(retrieved_chunks)} | "
            f"Retrieval Time: {retrieval_time:.3f}s | "
            f"LLM Time: {llm_time:.3f}s | "
            f"Total Processing Time: {total_time:.3f}s"
        )

        return RAGResponse(
            answer=answer_text,
            citations=citations_list,
            retrieved_chunks=retrieved_chunks,
            processing_time=round(total_time, 4)
        )
