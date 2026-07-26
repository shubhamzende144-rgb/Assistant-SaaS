from fastapi import APIRouter
from .auth import router as auth_router
from .students import router as students_router
from .admins import router as admins_router
from .colleges import router as colleges_router
from .documents import router as documents_router
from .uploads import router as uploads_router
from .chat import router as chat_router
from .connections import router as connections_router
from .erp import router as erp_router
from .library import router as library_router
from .email import router as email_router
from .crawler import router as crawler_router
from .analytics import router as analytics_router
from .notifications import router as notifications_router
from .settings import router as settings_router

api_v1_router = APIRouter(prefix="/api/v1")

api_v1_router.include_router(auth_router)
api_v1_router.include_router(students_router)
api_v1_router.include_router(admins_router)
api_v1_router.include_router(colleges_router)
api_v1_router.include_router(documents_router)
api_v1_router.include_router(uploads_router)
api_v1_router.include_router(chat_router)
api_v1_router.include_router(connections_router)
api_v1_router.include_router(erp_router)
api_v1_router.include_router(library_router)
api_v1_router.include_router(email_router)
api_v1_router.include_router(crawler_router)
api_v1_router.include_router(analytics_router)
api_v1_router.include_router(notifications_router)
api_v1_router.include_router(settings_router)
