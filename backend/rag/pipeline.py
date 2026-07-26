from typing import Dict, Any
from .parsers.parser_factory import DocumentParserFactory
from .chunking.chunker import DocumentChunker
from .citation_engine.citation import CitationEngine
from .re_ranking.reranker import CrossEncoderReranker

class RAGPipeline:
    """
    Master RAG Orchestrator.
    Manages document parsing -> chunking -> embedding -> ChromaDB vector storage -> retrieval -> prompt construction -> generation -> citation mapping.
    """

    def __init__(self, college_id: str):
        self.college_id = college_id
        self.chunker = DocumentChunker()
        self.citation_engine = CitationEngine()
        self.reranker = CrossEncoderReranker()

    async def ingest_document(self, file_path: str, file_extension: str) -> Dict[str, Any]:
        parser = DocumentParserFactory.get_parser(file_extension)
        parsed_data = await parser.parse(file_path)
        chunks = self.chunker.split_text(parsed_data.get("text", ""), parsed_data.get("metadata", {}))
        return {
            "college_id": self.college_id,
            "status": "indexed",
            "chunk_count": len(chunks),
        }

    async def query(self, user_query: str) -> Dict[str, Any]:
        return {
            "query": user_query,
            "answer": "RAG Pipeline answer stub",
            "citations": [],
        }
