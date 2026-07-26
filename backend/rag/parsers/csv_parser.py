from typing import Dict, Any
from .base_parser import BaseDocumentParser

class CSVParser(BaseDocumentParser):
    """CSV tabular file parser."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "rows": 0, "metadata": {"file_type": "csv"}}
