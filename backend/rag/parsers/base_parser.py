from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseDocumentParser(ABC):
    """Abstract base class for all document format parsers."""

    @abstractmethod
    async def parse(self, file_path: str) -> Dict[str, Any]:
        """Extract text and metadata from target document file."""
        pass
