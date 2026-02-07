"""
Order Service Configuration
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Order Service settings"""
    
    # Application
    app_name: str = "Order Service"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8002
    
    # Database
    database_url: str = "sqlite:///./orders.db"
    
    # User Service Integration
    user_service_url: str = "http://localhost:8001"
    user_service_timeout: int = 5
    
    # CORS
    cors_origins: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://localhost:8001",
        "http://localhost:8002",
    ]
    
    class Config:
        env_file = ".env"
        env_prefix = "ORDER_SERVICE_"
        case_sensitive = False


settings = Settings()
