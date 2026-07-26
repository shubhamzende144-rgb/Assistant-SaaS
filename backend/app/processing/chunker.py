import logging
from typing import List

logger = logging.getLogger(__name__)

def chunk_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 100) -> List[str]:
    """
    Splits input text into chunks of approximately 800-1000 characters,
    preserving paragraph and sentence boundaries where possible, with consecutive overlap.

    Args:
        text (str): Input text content extracted from PDF document.
        chunk_size (int): Target maximum size per chunk in characters (default 1000).
        chunk_overlap (int): Overlap length in characters between consecutive chunks (default 100).

    Returns:
        List[str]: Ordered list of non-empty text chunk strings.
    """
    if not text or not text.strip():
        return []

    cleaned_text = text.strip()
    if len(cleaned_text) <= chunk_size:
        return [cleaned_text]

    # Structural hierarchy of split separators
    separators = ["\n\n", "\n", ". ", "? ", "! ", "; ", " "]

    def _recursive_split(content: str, sep_idx: int) -> List[str]:
        if not content or not content.strip():
            return []
        if len(content) <= chunk_size:
            return [content.strip()]

        if sep_idx >= len(separators):
            # Fallback: Hard character-level slice with overlap
            hard_chunks = []
            start = 0
            while start < len(content):
                end = min(start + chunk_size, len(content))
                chunk_slice = content[start:end].strip()
                if chunk_slice:
                    hard_chunks.append(chunk_slice)
                if end >= len(content):
                    break
                start += (chunk_size - chunk_overlap)
            return hard_chunks

        sep = separators[sep_idx]
        parts = content.split(sep)
        
        chunks = []
        current_acc = ""

        for i, part in enumerate(parts):
            # Reattach separator to maintain formatting for sentence/paragraph boundaries
            token = part + sep if (i < len(parts) - 1 and sep in [". ", "? ", "! ", "; ", " "]) else part
            if sep in ["\n\n", "\n"] and i < len(parts) - 1:
                token = part + sep

            if not token:
                continue

            if len(token) > chunk_size:
                if current_acc.strip():
                    chunks.append(current_acc.strip())
                    current_acc = ""
                # Recursively split large sub-block using next separator
                sub_chunks = _recursive_split(token, sep_idx + 1)
                chunks.extend(sub_chunks)
            elif len(current_acc) + len(token) <= chunk_size:
                current_acc += token
            else:
                if current_acc.strip():
                    chunks.append(current_acc.strip())

                # Build overlap prefix from the tail of current_acc
                overlap_prefix = current_acc[-chunk_overlap:] if len(current_acc) >= chunk_overlap else current_acc
                current_acc = overlap_prefix + token

        if current_acc.strip():
            chunks.append(current_acc.strip())

        return chunks

    raw_chunks = _recursive_split(cleaned_text, 0)
    final_chunks = [c for c in raw_chunks if c and len(c.strip()) > 0]

    avg_size = sum(len(c) for c in final_chunks) // len(final_chunks) if final_chunks else 0
    logger.info(
        f"Chunked text ({len(cleaned_text)} total chars) into {len(final_chunks)} chunks "
        f"(Avg size: {avg_size} chars)."
    )

    return final_chunks
