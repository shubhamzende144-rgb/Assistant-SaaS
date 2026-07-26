from typing import Dict, Any, List
from .base import BaseConnector

class DocumentConnector(BaseConnector):
    """Connector for Local File Storage documents."""

    async def test_connection(self) -> bool:
        return True

    async def fetch_records(self, limit: int = 100) -> List[Dict[str, Any]]:
        return []

    async def sync(self) -> Dict[str, Any]:
        return {"status": "success", "synced_files": 0}

    def get_status(self) -> str:
        return "IDLE"
