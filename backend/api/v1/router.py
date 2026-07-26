from fastapi import APIRouter
from app.auth.router import router as auth_router
from app.departments.router import router as departments_router
from app.courses.router import router as courses_router
from app.documents.router import router as documents_router

api_v1_router = APIRouter(prefix="/api/v1")

api_v1_router.include_router(auth_router)
api_v1_router.include_router(departments_router)
api_v1_router.include_router(courses_router)
api_v1_router.include_router(documents_router)
