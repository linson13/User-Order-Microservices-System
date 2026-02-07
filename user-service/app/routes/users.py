"""
User Service API Routes
"""

from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database.session import get_db
from app.schemas.user import (
    UserCreate, UserUpdate, UserResponse, 
    UserListResponse, MessageResponse
)
from app.services.user_service import UserService

router = APIRouter(prefix="/api/v1/users", tags=["Users"])


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user"
)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
) -> UserResponse:
    """
    Create a new user account.
    
    - **username**: Unique username (3-50 characters)
    - **email**: Valid email address
    - **full_name**: User's full name (optional)
    """
    created_user = UserService.create_user(db, user)
    return created_user


@router.get(
    "",
    response_model=UserListResponse,
    summary="Get all users"
)
def get_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    is_active: Optional[bool] = Query(None),
    db: Session = Depends(get_db)
) -> UserListResponse:
    """
    Get list of users with optional filtering.
    
    - **skip**: Number of users to skip
    - **limit**: Maximum users to return
    - **is_active**: Filter by active status
    """
    users, total = UserService.get_users(db, skip, limit, is_active)
    
    return UserListResponse(
        users=users,
        total=total,
        skip=skip,
        limit=limit
    )


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user by ID"
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
) -> UserResponse:
    """
    Get a specific user by ID.
    
    - **user_id**: User identifier
    """
    user = UserService.get_user(db, user_id)
    return user


@router.get(
    "/username/{username}",
    response_model=UserResponse,
    summary="Get user by username"
)
def get_user_by_username(
    username: str,
    db: Session = Depends(get_db)
) -> UserResponse:
    """Get user by username"""
    user = UserService.get_user_by_username(db, username)
    if not user:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Update user"
)
def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db)
) -> UserResponse:
    """
    Update user information.
    
    - **user_id**: User to update
    - Provide fields to update
    """
    updated_user = UserService.update_user(db, user_id, user_update)
    return updated_user


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete user"
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a user permanently.
    
    - **user_id**: User to delete
    """
    UserService.delete_user(db, user_id)
    return None


@router.head(
    "/{user_id}",
    summary="Check if user exists"
)
def check_user_exists(
    user_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Check if user exists (returns 200 if exists, 404 if not).
    Used by other services to validate user IDs.
    """
    if not UserService.check_user_exists(db, user_id):
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="User not found")
    return None
