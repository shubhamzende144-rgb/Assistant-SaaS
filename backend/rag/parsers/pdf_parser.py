from typing import Dict, Any
from .base_parser import BaseDocumentParser

class PDFParser(BaseDocumentParser):
    """PDF file parser utilizing PyPDF / pdfplumber."""
    async def parse(self, file_path: str) -> Dict[str, Any]:
        return {"text": "", "pages": 0, "metadata": {"file_type": "pdf"}}
