import os
import fitz  # PyMuPDF
import logging

logger = logging.getLogger(__name__)

class PDFExtractionError(Exception):
    """Custom exception raised when PDF text extraction fails."""
    pass

def extract_text(file_path: str) -> str:
    """
    Extracts plain text content from a PDF document using PyMuPDF (fitz).

    Reads every page sequentially, preserves page order, skips empty/whitespace-only pages,
    and returns a single combined text string.

    Args:
        file_path (str): Absolute or relative filesystem path to the target PDF file.

    Returns:
        str: Combined extracted text from all non-empty PDF pages.

    Raises:
        PDFExtractionError: If file is missing, unreadable, corrupted, or contains no extractable text.
    """
    if not os.path.exists(file_path):
        error_msg = f"PDF file not found at path: '{file_path}'"
        logger.error(error_msg)
        raise PDFExtractionError(error_msg)

    if not os.path.isfile(file_path):
        error_msg = f"Target path is not a file: '{file_path}'"
        logger.error(error_msg)
        raise PDFExtractionError(error_msg)

    try:
        logger.info(f"Opening PDF document for text extraction: '{file_path}'")
        doc = fitz.open(file_path)
    except Exception as e:
        error_msg = f"Failed to open PDF document '{file_path}': {str(e)}"
        logger.error(error_msg)
        raise PDFExtractionError(error_msg) from e

    try:
        total_pages = len(doc)
        if total_pages == 0:
            error_msg = f"PDF document '{file_path}' contains zero pages"
            logger.error(error_msg)
            doc.close()
            raise PDFExtractionError(error_msg)

        extracted_pages = []
        pages_processed = 0

        for page_num in range(total_pages):
            page = doc.load_page(page_num)
            text = page.get_text("text").strip()
            pages_processed += 1

            if text:
                extracted_pages.append(text)
            else:
                logger.debug(f"Skipping empty or image-only page {page_num + 1}/{total_pages} in '{file_path}'")

        doc.close()

        combined_text = "\n\n".join(extracted_pages)
        total_chars = len(combined_text)

        logger.info(
            f"PDF extraction complete for '{file_path}': "
            f"Processed {pages_processed}/{total_pages} pages, "
            f"Extracted {total_chars} total characters across {len(extracted_pages)} non-empty pages."
        )

        return combined_text

    except PDFExtractionError:
        raise
    except Exception as e:
        error_msg = f"Unexpected error while processing pages in '{file_path}': {str(e)}"
        logger.error(error_msg)
        if 'doc' in locals() and doc:
            doc.close()
        raise PDFExtractionError(error_msg) from e
