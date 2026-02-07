"""
Health Check Routes for Order Service
"""

from fastapi import APIRouter
from datetime import datetime
from app.schemas.order import HealthResponse
from app.config import settings
from app.clients.user_client import user_service_client

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint for Order Service.
    Also checks User Service connectivity.
    """
    # Check User Service health
    user_service_healthy = await user_service_client.check_health()
    user_service_status = "healthy" if user_service_healthy else "unhealthy"
    
    return HealthResponse(
        status="healthy",
        service=settings.app_name,
        timestamp=datetime.utcnow(),
        user_service_status=user_service_status
    )


@router.get("/")
def root():
    """Root endpoint"""
    return {
        "service": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "docs": "/docs",
        "user_service": settings.user_service_url
    }
