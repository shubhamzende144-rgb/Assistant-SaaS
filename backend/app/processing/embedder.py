import time
import logging
from typing import List, Optional
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

DEFAULT_MODEL_NAME = "BAAI/bge-small-en-v1.5"

class EmbeddingGenerationError(Exception):
    """Custom exception raised when vector embedding generation fails."""
    pass

class EmbeddingService:
    """
    Singleton service class for generating dense vector embeddings using SentenceTransformers.
    Loads the BAAI/bge-small-en-v1.5 model once during application startup and reuses it across calls.
    """

    _instance: Optional["EmbeddingService"] = None
    _model: Optional[SentenceTransformer] = None

    def __init__(self, model_name: str = DEFAULT_MODEL_NAME):
        self.model_name = model_name

    @classmethod
    def get_instance(cls, model_name: str = DEFAULT_MODEL_NAME) -> "EmbeddingService":
        """Get or initialize the global singleton EmbeddingService instance."""
        if cls._instance is None:
            cls._instance = EmbeddingService(model_name)
            cls._instance._load_model()
        return cls._instance

    def _load_model(self) -> None:
        """Loads the SentenceTransformer model into memory if not already loaded."""
        if self._model is None:
            try:
                start_time = time.time()
                logger.info(f"Initializing EmbeddingService with model '{self.model_name}'...")
                self._model = SentenceTransformer(self.model_name)
                elapsed = time.time() - start_time
                
                get_dim = getattr(self._model, "get_embedding_dimension", getattr(self._model, "get_sentence_embedding_dimension", None))
                dimension = get_dim() if get_dim else 384
                
                logger.info(
                    f"Successfully loaded '{self.model_name}' in {elapsed:.2f}s. "
                    f"Embedding dimension: {dimension}d."
                )
            except Exception as e:
                error_msg = f"Failed to load embedding model '{self.model_name}': {str(e)}"
                logger.error(error_msg)
                raise EmbeddingGenerationError(error_msg) from e

    def generate_embeddings(self, texts: List[str], batch_size: int = 32) -> List[List[float]]:
        """
        Generate dense vector embeddings for a list of text strings in batches.

        Args:
            texts (List[str]): List of text strings to embed.
            batch_size (int): Batch size for vector encoding (default 32).

        Returns:
            List[List[float]]: List of float vector embeddings.
        """
        if not texts:
            return []

        # Filter and validate non-empty strings
        clean_texts = [t.strip() for t in texts if t and t.strip()]
        if not clean_texts:
            raise EmbeddingGenerationError("Input texts list contains only empty strings")

        if self._model is None:
            self._load_model()

        try:
            start_time = time.time()
            embeddings_array = self._model.encode(
                clean_texts,
                batch_size=batch_size,
                show_progress_bar=False,
                convert_to_numpy=True,
                normalize_embeddings=True
            )
            elapsed_time = time.time() - start_time
            dimension = int(embeddings_array.shape[1]) if len(embeddings_array.shape) > 1 else len(embeddings_array[0])

            logger.info(
                f"Embedding Pipeline: Processed {len(clean_texts)} chunks | "
                f"Dimension: {dimension}d | Processing Time: {elapsed_time:.3f}s"
            )

            return [vec.tolist() for vec in embeddings_array]

        except Exception as e:
            error_msg = f"Error generating batch embeddings: {str(e)}"
            logger.error(error_msg)
            raise EmbeddingGenerationError(error_msg) from e

    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate a single dense vector embedding for a single text string.

        Args:
            text (str): Input text string.

        Returns:
            List[float]: Single float vector embedding.
        """
        if not text or not text.strip():
            raise EmbeddingGenerationError("Cannot generate embedding for empty text string")

        results = self.generate_embeddings([text])
        if not results:
            raise EmbeddingGenerationError("Failed to produce vector embedding")
        return results[0]
