import logging
from typing import List

logger = logging.getLogger(__name__)

TARGET_CHUNK_SIZE = 900
MAX_CHUNK_SIZE = 1000
MIN_CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

def chunk_text(
    text: str,
    target_size: int = TARGET_CHUNK_SIZE,
    max_size: int = MAX_CHUNK_SIZE,
    min_size: int = MIN_CHUNK_SIZE,
    overlap: int = CHUNK_OVERLAP
) -> List[str]:
    """
    Splits input text into semantic chunks enforcing target (900 chars), max (1000 chars),
    and min (500 chars) size bounds with 100-character consecutive overlap, preserving
    paragraph and sentence boundaries whenever possible.

    Args:
        text (str): Extracted document text.
        target_size (int): Preferred chunk character length (default 900).
        max_size (int): Maximum allowable chunk character length (default 1000).
        min_size (int): Minimum desirable chunk character length (default 500).
        overlap (int): Consecutive overlap length in characters (default 100).

    Returns:
        List[str]: Sequential list of non-empty semantic text chunks.
    """
    if not text or not text.strip():
        return []

    cleaned_text = text.strip()
    if len(cleaned_text) <= max_size:
        return [cleaned_text]

    separators = ["\n\n", "\n", ". ", "? ", "! ", "; ", " "]

    def _split_recursive(content: str, sep_idx: int) -> List[str]:
        if not content or not content.strip():
            return []

        if len(content) <= target_size:
            return [content.strip()]

        if sep_idx >= len(separators):
            # Hard boundary split if no natural separator fits
            chunks = []
            start = 0
            while start < len(content):
                end = min(start + target_size, len(content))
                slice_str = content[start:end].strip()
                if slice_str:
                    chunks.append(slice_str)
                if end >= len(content):
                    break
                start += (target_size - overlap)
            return chunks

        sep = separators[sep_idx]
        parts = content.split(sep)
        
        raw_splits = []
        current_buf = ""

        for i, part in enumerate(parts):
            token = part + sep if (i < len(parts) - 1 and sep in [". ", "? ", "! ", "; ", " "]) else part
            if sep in ["\n\n", "\n"] and i < len(parts) - 1:
                token = part + sep

            if not token:
                continue

            if len(token) > target_size:
                if current_buf.strip():
                    raw_splits.append(current_buf.strip())
                    current_buf = ""
                sub_splits = _split_recursive(token, sep_idx + 1)
                raw_splits.extend(sub_splits)
            elif len(current_buf) + len(token) <= target_size:
                current_buf += token
            else:
                if current_buf.strip():
                    raw_splits.append(current_buf.strip())

                # Add overlap prefix from previous chunk tail
                overlap_prefix = current_buf[-overlap:] if len(current_buf) >= overlap else current_buf
                current_buf = overlap_prefix + token

        if current_buf.strip():
            raw_splits.append(current_buf.strip())

        return raw_splits

    initial_chunks = _split_recursive(cleaned_text, 0)
    
    # Post-processing pass: Combine small adjacent fragments to satisfy min_size (500 chars)
    final_chunks = []
    current_chunk = ""

    for chunk in initial_chunks:
        if not chunk or not chunk.strip():
            continue
            
        if not current_chunk:
            current_chunk = chunk
        elif len(current_chunk) < min_size or (len(current_chunk) + len(chunk) + 2 <= max_size):
            if len(current_chunk) + len(chunk) + 2 <= max_size:
                current_chunk = current_chunk + "\n\n" + chunk
            else:
                final_chunks.append(current_chunk.strip())
                current_chunk = chunk
        else:
            final_chunks.append(current_chunk.strip())
            current_chunk = chunk

    if current_chunk.strip():
        if final_chunks and len(current_chunk) < min_size and (len(final_chunks[-1]) + len(current_chunk) + 2 <= max_size):
            final_chunks[-1] = (final_chunks[-1] + "\n\n" + current_chunk).strip()
        else:
            final_chunks.append(current_chunk.strip())

    avg_size = sum(len(c) for c in final_chunks) // len(final_chunks) if final_chunks else 0

    logger.info(
        f"Text chunker completed: Processed {len(cleaned_text)} characters into {len(final_chunks)} chunks "
        f"(Target: {target_size}, Max: {max_size}, Min: {min_size}, Overlap: {overlap}, Avg size: {avg_size} chars)."
    )

    return final_chunks
