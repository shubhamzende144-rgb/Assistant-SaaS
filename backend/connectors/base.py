from abc import ABC, abstractmethod
from typing import Dict, Any, List

class BaseConnector(ABC):
    """
    Abstract Base Class for all CampusAI connectors.
    Every connector must inherit from BaseConnector and implement standard lifecycle methods.
    """
    def __init__(self, college_id: str, config: Dict[str, Any]):
        self.college_id = college_id
        self.config = config

    @abstractmethod
    async def test_connection(self) -> bool:
        """Verify endpoint connectivity and credentials."""
        pass

    @abstractmethod
    async def fetch_records(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Fetch raw records from the remote target system."""
        pass

    @abstractmethod
    async def sync(self) -> Dict[str, Any]:
        """Perform full sync and ingest documents into RAG ChromaDB collection."""
        pass

    @abstractmethod
    def get_status(self) -> str:
        """Return current status of connector."""
        pass
