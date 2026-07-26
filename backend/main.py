from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings
from middleware.tenant_middleware import MultiTenantMiddleware
from api.v1.router import api_v1_router
from app.auth.router import router as auth_router
from app.departments.router import router as departments_router
from app.courses.router import router as courses_router
from app.documents.router import router as documents_router
from app.chat.router import router as chat_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Multi-Tenant Scoping Middleware
app.add_middleware(MultiTenantMiddleware)

# Include Auth, Department, Course, Document, and Chat Module Routers
app.include_router(auth_router)
app.include_router(departments_router)
app.include_router(courses_router)
app.include_router(documents_router)
app.include_router(chat_router)

# Include API v1 Router
app.include_router(api_v1_router)

@app.get("/")
async def root_health_check():
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "environment": settings.ENVIRONMENT,
    }
