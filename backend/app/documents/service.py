import os
import uuid
import time
import logging
from datetime import datetime
from typing import List, Optional
from fastapi import HTTPException, status, UploadFile
from sqlalchemy.orm import Session
from database.repositories.document_repository import DocumentRepository
from database.repositories.document_chunk_repository import DocumentChunkRepository
from database.repositories.college_repository import CollegeRepository
from database.repositories.department_repository import DepartmentRepository
from database.models import Document, User
from app.processing.pdf_extractor import extract_text, PDFExtractionError
from app.processing.chunker import chunk_text
from app.processing.embedder import EmbeddingService, EmbeddingGenerationError
from app.vectorstore.chroma_service import ChromaService, ChromaStoreError
from .schemas import DocumentResponse

logger = logging.getLogger(__name__)

# Constants
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB limit
ALLOWED_MIME_TYPES = ["application/pdf"]
STORAGE_BASE_DIR = os.getenv("LOCAL_STORAGE_BASE_PATH", "./storage")

class DocumentService:
    """
    Service class encapsulating Document file upload, text extraction, semantic chunking,
    embedding generation, and ChromaDB vector persistence.
    """

    def __init__(self, db: Session):
        self.db = db
        self.doc_repo = DocumentRepository(db)
        self.chunk_repo = DocumentChunkRepository(db)
        self.college_repo = CollegeRepository(db)
        self.dept_repo = DepartmentRepository(db)

    def upload_document(
        self,
        current_user: User,
        file: UploadFile,
        title: str,
        department_id: Optional[str] = None
    ) -> DocumentResponse:
        """
        Uploads a PDF document to local storage, saves metadata in PostgreSQL,
        executes text extraction, chunking, embedding generation, and ChromaDB vector persistence
        with full transaction rollback safety.

        Restricted to Admin / Super Admin roles.
        """
        college_id = current_user.college_id

        # 1. Validate File Extension and MIME Type
        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only PDF documents (.pdf) are allowed for upload"
            )

        if file.content_type and file.content_type not in ALLOWED_MIME_TYPES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unsupported file content type '{file.content_type}'. Must be application/pdf"
            )

        # 2. Read and Validate File Size
        file_bytes = file.file.read()
        file_size = len(file_bytes)

        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"File size exceeds maximum allowed limit of {MAX_FILE_SIZE // (1024 * 1024)}MB"
            )

        if file_size == 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot upload an empty file"
            )

        # 3. Validate Department (if provided)
        if department_id:
            dept = self.dept_repo.get_by_id(department_id)
            if not dept:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Department with ID '{department_id}' not found"
                )
            if current_user.role != "super_admin" and dept.college_id != college_id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Department does not belong to your college institution"
                )

        # 4. Save File to Disk
        doc_id = str(uuid.uuid4())
        college_storage_dir = os.path.join(STORAGE_BASE_DIR, "documents", college_id)
        os.makedirs(college_storage_dir, exist_ok=True)

        target_file_path = os.path.join(college_storage_dir, f"{doc_id}.pdf")
        with open(target_file_path, "wb") as f:
            f.write(file_bytes)

        # 5. Save Initial Metadata in PostgreSQL
        doc_attributes = {
            "id": doc_id,
            "college_id": college_id,
            "uploaded_by": current_user.id,
            "department_id": department_id,
            "title": title.strip(),
            "file_name": file.filename,
            "file_path": target_file_path,
            "file_size": file_size,
            "mime_type": "application/pdf",
            "status": "uploaded"
        }

        doc = self.doc_repo.create(doc_attributes)
        logger.info(f"Document '{doc.title}' ({doc.file_name}, {file_size} bytes) uploaded to {target_file_path}")

        # 6. Execute Extraction -> Chunking -> Embedding -> ChromaDB Persistence Pipeline
        try:
            doc = self.doc_repo.update(doc, {"status": "processing"})
            logger.info(f"Document '{doc.id}' status updated to PROCESSING")

            # Step 6.1: Extract text from PDF
            extracted_text = extract_text(target_file_path)

            # Step 6.2: Chunk text (Target 900, Max 1000, Min 500, Overlap 100)
            raw_chunks = chunk_text(
                extracted_text, 
                target_size=900, 
                max_size=1000, 
                min_size=500, 
                overlap=100
            )

            # Step 6.3: Persist chunks to PostgreSQL
            chunks_payload = [
                {
                    "id": str(uuid.uuid4()),
                    "document_id": doc.id,
                    "chunk_index": idx,
                    "text": chunk_body,
                    "character_count": len(chunk_body)
                }
                for idx, chunk_body in enumerate(raw_chunks)
            ]

            if chunks_payload:
                created_chunks = self.chunk_repo.create_many(chunks_payload)
                num_chunks = len(created_chunks)
                avg_chunk_size = sum(c.character_count for c in created_chunks) // num_chunks
                logger.info(
                    f"Document '{doc.id}' successfully chunked & persisted to DB: "
                    f"Total Chunks: {num_chunks}, Average Chunk Size: {avg_chunk_size} characters."
                )

                # Step 6.4: Generate vector embeddings
                embedder = EmbeddingService.get_instance()
                chunk_texts = [c.text for c in created_chunks]

                emb_start = time.time()
                embeddings = embedder.generate_embeddings(chunk_texts)
                emb_elapsed = time.time() - emb_start
                emb_dim = len(embeddings[0]) if embeddings else 0

                logger.info(
                    f"Embedding Pipeline for Document '{doc.id}': "
                    f"Processed {len(embeddings)} chunks | "
                    f"Embedding Dimension: {emb_dim}d | "
                    f"Processing Time: {emb_elapsed:.3f}s"
                )

                # Step 6.5: Store vectors & metadata in ChromaDB
                chroma_service = ChromaService.get_instance()
                chunk_ids = [c.id for c in created_chunks]
                metadatas = [
                    {
                        "document_id": doc.id,
                        "chunk_id": c.id,
                        "college_id": doc.college_id,
                        "department_id": doc.department_id if doc.department_id else "",
                        "chunk_index": c.chunk_index,
                        "title": doc.title
                    }
                    for c in created_chunks
                ]

                chroma_start = time.time()
                num_stored = chroma_service.add_chunks(
                    chunk_ids=chunk_ids,
                    texts=chunk_texts,
                    embeddings=embeddings,
                    metadatas=metadatas
                )
                chroma_elapsed = time.time() - chroma_start
                col_count = chroma_service.collection_count()

                logger.info(
                    f"ChromaDB Persistence for Document '{doc.id}': "
                    f"Stored {num_stored} vectors | "
                    f"Collection Total: {col_count} vectors | "
                    f"Processing Time: {chroma_elapsed:.3f}s"
                )
            else:
                logger.warning(f"No text chunks generated for Document '{doc.id}'.")

            doc = self.doc_repo.update(doc, {
                "status": "processed",
                "processed_at": datetime.utcnow()
            })
            logger.info(f"Document '{doc.id}' status updated to PROCESSED.")

        except PDFExtractionError as pe:
            self.db.rollback()
            logger.error(f"PDF extraction failed for document '{doc.id}': {pe}")
            doc = self.doc_repo.update(doc, {"status": "failed"})

        except EmbeddingGenerationError as ee:
            self.db.rollback()
            logger.error(f"Embedding generation failed for document '{doc.id}': {ee}")
            doc = self.doc_repo.update(doc, {"status": "failed"})

        except ChromaStoreError as cse:
            self.db.rollback()
            logger.error(f"ChromaDB storage failed for document '{doc.id}': {cse}")
            doc = self.doc_repo.update(doc, {"status": "failed"})

        except Exception as e:
            self.db.rollback()
            logger.error(f"Unexpected error during RAG pipeline processing for document '{doc.id}': {e}")
            doc = self.doc_repo.update(doc, {"status": "failed"})

        return DocumentResponse.model_validate(doc)

    def get_documents(
        self, 
        current_user: User, 
        college_id: Optional[str] = None,
        department_id: Optional[str] = None
    ) -> List[DocumentResponse]:
        """List documents. Multi-tenant scoping ensures users view their college's documents."""
        target_college_id = college_id
        if current_user.role != "super_admin":
            target_college_id = current_user.college_id

        if target_college_id:
            documents = self.doc_repo.list_by_college(target_college_id, department_id=department_id)
        else:
            documents = self.doc_repo.get_all()

        return [DocumentResponse.model_validate(d) for d in documents]

    def get_document_by_id(self, current_user: User, document_id: str) -> DocumentResponse:
        """Fetch single document metadata by ID."""
        doc = self.doc_repo.get_by_id(document_id)
        if not doc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Document with ID '{document_id}' not found"
            )

        if current_user.role != "super_admin" and doc.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to documents outside your college institution"
            )

        return DocumentResponse.model_validate(doc)

    def delete_document(self, current_user: User, document_id: str) -> None:
        """Delete document physical file, PostgreSQL metadata record, and ChromaDB vector embeddings."""
        doc = self.doc_repo.get_by_id(document_id)
        if not doc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Document with ID '{document_id}' not found"
            )

        if current_user.role != "super_admin" and doc.college_id != current_user.college_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Cannot delete document of another college institution"
            )

        # 1. Remove vectors from ChromaDB
        try:
            chroma_service = ChromaService.get_instance()
            chroma_service.delete_document(document_id)
        except Exception as ce:
            logger.error(f"Error removing ChromaDB vectors for document '{document_id}': {ce}")

        # 2. Remove file from disk
        if os.path.exists(doc.file_path):
            try:
                os.remove(doc.file_path)
            except Exception as e:
                logger.error(f"Failed to remove file '{doc.file_path}': {e}")

        # 3. Delete database record (chunks cascade delete automatically)
        self.doc_repo.delete(document_id)
        logger.info(f"Document '{document_id}', physical file, and ChromaDB vectors deleted by user {current_user.id}")
