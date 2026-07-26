import os
import time
import logging
from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings

logger = logging.getLogger(__name__)

DEFAULT_CHROMA_PATH = os.getenv("CHROMA_PERSIST_DIRECTORY", "./storage/chroma")
COLLECTION_NAME = "campus_documents"

class ChromaStoreError(Exception):
    """Custom exception raised when ChromaDB vector storage operations fail."""
    pass

class ChromaService:
    """
    Singleton service class encapsulating local ChromaDB persistent vector storage operations.
    Manages persistent storage under ./storage/chroma and collection 'campus_documents'.
    """

    _instance: Optional["ChromaService"] = None

    def __init__(self, persist_directory: str = DEFAULT_CHROMA_PATH):
        self.persist_directory = persist_directory
        self._client: Optional[chromadb.PersistentClient] = None
        self._collection = None

    @classmethod
    def get_instance(cls, persist_directory: str = DEFAULT_CHROMA_PATH) -> "ChromaService":
        """Get or initialize the global singleton ChromaService instance."""
        if cls._instance is None:
            cls._instance = ChromaService(persist_directory)
            cls._instance._init_client()
        return cls._instance

    def _init_client(self) -> None:
        """Initializes ChromaDB PersistentClient and gets/creates 'campus_documents' collection."""
        if self._client is None:
            try:
                os.makedirs(self.persist_directory, exist_ok=True)
                logger.info(f"Initializing ChromaDB PersistentClient at '{self.persist_directory}'...")

                self._client = chromadb.PersistentClient(
                    path=self.persist_directory,
                    settings=Settings(anonymized_telemetry=False)
                )

                self._collection = self._client.get_or_create_collection(
                    name=COLLECTION_NAME,
                    metadata={"hnsw:space": "cosine"}
                )

                count = self._collection.count()
                logger.info(f"ChromaDB initialized collection '{COLLECTION_NAME}' with {count} existing vectors.")

            except Exception as e:
                error_msg = f"Failed to initialize ChromaDB PersistentClient at '{self.persist_directory}': {str(e)}"
                logger.error(error_msg)
                raise ChromaStoreError(error_msg) from e

    def add_chunks(
        self,
        chunk_ids: List[str],
        texts: List[str],
        embeddings: List[List[float]],
        metadatas: List[Dict[str, Any]]
    ) -> int:
        """
        Persists vector embeddings and metadata for document chunks into ChromaDB.
        Uses upsert to safely handle duplicate insertions.

        Args:
            chunk_ids (List[str]): List of unique chunk primary key IDs.
            texts (List[str]): Raw text content for each chunk.
            embeddings (List[List[float]]): List of dense float vector embeddings.
            metadatas (List[Dict[str, Any]]): Metadata dictionaries for each chunk.

        Returns:
            int: Number of vector chunks successfully stored/upserted.
        """
        if not chunk_ids or not texts or not embeddings or not metadatas:
            logger.warning("Empty payload passed to ChromaService.add_chunks. Skipping.")
            return 0

        if len(chunk_ids) != len(texts) or len(chunk_ids) != len(embeddings) or len(chunk_ids) != len(metadatas):
            raise ChromaStoreError(
                f"Mismatch in Chroma payload lengths: ids={len(chunk_ids)}, texts={len(texts)}, "
                f"embeddings={len(embeddings)}, metadatas={len(metadatas)}"
            )

        if self._client is None or self._collection is None:
            self._init_client()

        # Sanitize metadata values (ChromaDB requires primitives: str, int, float, bool)
        sanitized_metadatas = []
        for meta in metadatas:
            clean_meta = {}
            for k, v in meta.items():
                if v is None:
                    clean_meta[k] = ""
                elif isinstance(v, (str, int, float, bool)):
                    clean_meta[k] = v
                else:
                    clean_meta[k] = str(v)
            sanitized_metadatas.append(clean_meta)

        try:
            start_time = time.time()

            self._collection.upsert(
                ids=chunk_ids,
                documents=texts,
                embeddings=embeddings,
                metadatas=sanitized_metadatas
            )

            elapsed_time = time.time() - start_time
            total_count = self._collection.count()

            logger.info(
                f"ChromaDB Vector Store: Upserted {len(chunk_ids)} vectors for collection '{COLLECTION_NAME}' | "
                f"Collection Total: {total_count} vectors | Processing Time: {elapsed_time:.3f}s"
            )

            return len(chunk_ids)

        except Exception as e:
            error_msg = f"Failed to add/upsert chunks into ChromaDB: {str(e)}"
            logger.error(error_msg)
            raise ChromaStoreError(error_msg) from e

    def query_vectors(
        self,
        query_embedding: List[float],
        college_id: str,
        department_id: Optional[str] = None,
        top_k: int = 5
    ) -> Dict[str, Any]:
        """
        Executes semantic vector similarity search against ChromaDB collection with multi-tenant filtering.

        Args:
            query_embedding (List[float]): Dense vector representation of user query.
            college_id (str): Target college ID for strict multi-tenant isolation.
            department_id (Optional[str]): Target department ID. If provided, includes department chunks & college-wide chunks.
            top_k (int): Number of top matching vector results to return.

        Returns:
            Dict[str, Any]: ChromaDB query result dictionary containing documents, metadatas, distances, and ids.
        """
        if self._client is None or self._collection is None:
            self._init_client()

        # Build multi-tenant metadata filter
        if department_id:
            where_clause = {
                "$and": [
                    {"college_id": college_id},
                    {
                        "$or": [
                            {"department_id": department_id},
                            {"department_id": ""}
                        ]
                    }
                ]
            }
        else:
            where_clause = {"college_id": college_id}

        try:
            start_time = time.time()
            results = self._collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                where=where_clause,
                include=["documents", "metadatas", "distances"]
            )
            elapsed = time.time() - start_time
            num_returned = len(results["ids"][0]) if results and results.get("ids") else 0
            logger.info(f"ChromaDB Query executed in {elapsed:.3f}s | Results returned: {num_returned}")
            return results
        except Exception as e:
            error_msg = f"Failed to execute vector query against ChromaDB: {str(e)}"
            logger.error(error_msg)
            raise ChromaStoreError(error_msg) from e

    def delete_document(self, document_id: str) -> None:
        """
        Deletes all vector embeddings associated with a specific document_id from ChromaDB.

        Args:
            document_id (str): Primary key UUID of the target document.
        """
        if not document_id:
            return

        if self._client is None or self._collection is None:
            self._init_client()

        try:
            start_time = time.time()
            self._collection.delete(where={"document_id": document_id})
            elapsed = time.time() - start_time
            count = self._collection.count()
            logger.info(
                f"ChromaDB Vector Store: Deleted vectors for document_id '{document_id}' in {elapsed:.3f}s. "
                f"Remaining Collection Total: {count} vectors."
            )
        except Exception as e:
            error_msg = f"Failed to delete document '{document_id}' vectors from ChromaDB: {str(e)}"
            logger.error(error_msg)
            raise ChromaStoreError(error_msg) from e

    def collection_count(self) -> int:
        """Returns the total number of vector embeddings stored in the ChromaDB collection."""
        if self._client is None or self._collection is None:
            self._init_client()
        return self._collection.count()
