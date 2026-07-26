from typing import Dict, Any
from .base_parser import BaseDocumentParser

class PPTXParser(BaseDocumentParser):
    """PowerPoint presentation parser utilizing python-pptx."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "slides": 0, "metadata": {"file_type": "pptx"}}
