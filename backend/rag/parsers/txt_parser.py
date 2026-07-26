from typing import Dict, Any
from .base_parser import BaseDocumentParser

class TXTParser(BaseDocumentParser):
    """Plain text parser."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "metadata": {"file_type": "txt"}}
