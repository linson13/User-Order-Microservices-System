"""
Health Check Routes for User Service
"""

from fastapi import APIRouter
from datetime import datetime
from app.schemas.user import HealthResponse
from app.config import settings

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Health check endpoint for User Service"""
    return HealthResponse(
        status="healthy",
        service=settings.app_name,
        timestamp=datetime.utcnow()
    )


@router.get("/")
def root():
    """Root endpoint"""
    return {
        "service": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "docs": "/docs"
    }
