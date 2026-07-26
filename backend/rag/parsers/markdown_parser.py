from typing import Dict, Any
from .base_parser import BaseDocumentParser

class MarkdownParser(BaseDocumentParser):
    """Markdown document parser."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "metadata": {"file_type": "md"}}
