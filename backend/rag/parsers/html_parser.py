from typing import Dict, Any
from .base_parser import BaseDocumentParser

class HTMLParser(BaseDocumentParser):
    """HTML document parser utilizing BeautifulSoup."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "metadata": {"file_type": "html"}}
