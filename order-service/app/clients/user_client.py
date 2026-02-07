"""
User Service Client
Handles communication with the User Service
"""

import httpx
from typing import Optional
import logging
from fastapi import HTTPException, status

from app.config import settings

logger = logging.getLogger(__name__)


class UserServiceClient:
    """Client for communicating with User Service"""
    
    def __init__(self):
        self.base_url = settings.user_service_url
        self.timeout = settings.user_service_timeout
    
    async def get_user(self, user_id: int) -> Optional[dict]:
        """
        Get user information from User Service.
        
        Args:
            user_id: User ID to fetch
            
        Returns:
            User data dictionary or None if not found
            
        Raises:
            HTTPException: If communication fails
        """
        url = f"{self.base_url}/api/v1/users/{user_id}"
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(url)
                
                if response.status_code == 200:
                    return response.json()
                elif response.status_code == 404:
                    return None
                else:
                    logger.error(f"User Service returned status {response.status_code}")
                    raise HTTPException(
                        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                        detail="User Service unavailable"
                    )
        except httpx.TimeoutException:
            logger.error(f"Timeout connecting to User Service at {url}")
            raise HTTPException(
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
                detail="User Service timeout"
            )
        except httpx.ConnectError:
            logger.error(f"Cannot connect to User Service at {url}")
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="User Service unavailable"
            )
        except Exception as e:
            logger.error(f"Error communicating with User Service: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error communicating with User Service"
            )
    
    async def validate_user(self, user_id: int) -> bool:
        """
        Validate if user exists.
        
        Args:
            user_id: User ID to validate
            
        Returns:
            True if user exists, False otherwise
            
        Raises:
            HTTPException: If communication fails
        """
        url = f"{self.base_url}/api/v1/users/{user_id}"
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.head(url)
                return response.status_code == 200
        except httpx.TimeoutException:
            logger.error(f"Timeout validating user {user_id}")
            raise HTTPException(
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
                detail="User Service timeout"
            )
        except httpx.ConnectError:
            logger.error(f"Cannot connect to User Service")
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="User Service unavailable"
            )
        except Exception as e:
            logger.error(f"Error validating user: {str(e)}")
            return False
    
    async def check_health(self) -> bool:
        """
        Check if User Service is healthy.
        
        Returns:
            True if healthy, False otherwise
        """
        url = f"{self.base_url}/health"
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(url)
                return response.status_code == 200
        except Exception:
            return False


# Global client instance
user_service_client = UserServiceClient()
