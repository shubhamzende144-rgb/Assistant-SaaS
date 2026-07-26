from typing import List, Optional
from fastapi import APIRouter, Depends, status, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from database.session import get_db
from database.models import User
from app.auth.dependencies import get_current_user
from .schemas import DocumentResponse
from .service import DocumentService

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
def upload_document(
    file: UploadFile = File(...),
    title: str = Form(...),
    department_id: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Upload a PDF document to local storage and save metadata in PostgreSQL.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may upload documents"
        )
    service = DocumentService(db)
    return service.upload_document(current_user, file=file, title=title, department_id=department_id)

@router.get("", response_model=List[DocumentResponse], status_code=status.HTTP_200_OK)
def list_documents(
    college_id: Optional[str] = None,
    department_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get list of document metadata.
    Available to Students, Admins, and Super Admins.
    """
    service = DocumentService(db)
    return service.get_documents(current_user, college_id=college_id, department_id=department_id)

@router.get("/{id}", response_model=DocumentResponse, status_code=status.HTTP_200_OK)
def get_document(
    id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get single document metadata by ID.
    Available to Students, Admins, and Super Admins.
    """
    service = DocumentService(db)
    return service.get_document_by_id(current_user, document_id=id)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(
    id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete document metadata and physical file from local storage.
    Restricted to Admin and Super Admin roles.
    """
    if current_user.role not in ["admin", "super_admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Super Admin roles may delete documents"
        )
    service = DocumentService(db)
    service.delete_document(current_user, document_id=id)
    return None
