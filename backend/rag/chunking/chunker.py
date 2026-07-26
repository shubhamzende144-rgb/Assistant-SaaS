from typing import List, Dict, Any

class DocumentChunker:
    """Splits raw text into semantic chunks for vector embedding generation."""

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_text(self, text: str, metadata: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Split text into chunk dicts containing chunk_index, text content, and metadata."""
        return [{"chunk_index": 0, "text": text, "metadata": metadata}]
