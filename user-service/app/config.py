"""
User Service Configuration
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """User Service settings"""
    
    # Application
    app_name: str = "User Service"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8001
    
    # Database
    database_url: str = "sqlite:///./users.db"
    
    # CORS
    cors_origins: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://localhost:8001",
        "http://localhost:8002",
    ]
    
    class Config:
        env_file = ".env"
        env_prefix = "USER_SERVICE_"
        case_sensitive = False


settings = Settings()
