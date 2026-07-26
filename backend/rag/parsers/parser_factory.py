from .base_parser import BaseDocumentParser
from .pdf_parser import PDFParser
from .docx_parser import DOCXParser
from .xlsx_parser import XLSXParser
from .csv_parser import CSVParser
from .txt_parser import TXTParser
from .pptx_parser import PPTXParser
from .html_parser import HTMLParser
from .markdown_parser import MarkdownParser

class DocumentParserFactory:
    """Factory for instantiating document parsers based on file extension."""

    _PARSERS = {
        "pdf": PDFParser,
        "docx": DOCXParser,
        "xlsx": XLSXParser,
        "csv": CSVParser,
        "txt": TXTParser,
        "pptx": PPTXParser,
        "html": HTMLParser,
        "htm": HTMLParser,
        "md": MarkdownParser,
        "markdown": MarkdownParser,
    }

    @classmethod
    def get_parser(cls, file_extension: str) -> BaseDocumentParser:
        ext = file_extension.lower().lstrip(".")
        parser_cls = cls._PARSERS.get(ext)
        if not parser_cls:
            raise ValueError(f"Unsupported document extension: {file_extension}")
        return parser_cls()
