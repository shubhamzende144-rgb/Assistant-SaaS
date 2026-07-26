from typing import Dict, Any
from .base_parser import BaseDocumentParser

class XLSXParser(BaseDocumentParser):
    """Excel spreadsheet parser utilizing openpyxl."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "sheets": [], "metadata": {"file_type": "xlsx"}}
