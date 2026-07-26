from typing import Dict, Any
from .base_parser import BaseDocumentParser

class DOCXParser(BaseDocumentParser):
    """Word document parser utilizing python-docx."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "paragraphs": 0, "metadata": {"file_type": "docx"}}
