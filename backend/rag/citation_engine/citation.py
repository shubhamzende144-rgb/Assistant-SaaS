from typing import List, Dict, Any

class CitationEngine:
    """Resolves retrieved ChromaDB chunks into structured citations."""

    def generate_citations(self, search_results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        citations = []
        for idx, res in enumerate(search_results):
            citations.append({
                "citation_index": idx + 1,
                "document_id": res.get("document_id"),
                "document_title": res.get("document_title", "Campus Knowledge Document"),
                "chunk_id": res.get("id"),
                "relevance_score": res.get("score", 0.0),
                "snippet": res.get("text", "")[:200],
            })
        return citations
