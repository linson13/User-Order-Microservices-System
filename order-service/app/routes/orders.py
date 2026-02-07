"""
Order Service API Routes
"""

from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database.session import get_db
from app.schemas.order import (
    OrderCreate, OrderUpdate, OrderResponse,
    OrderListResponse, OrderStatusUpdate, MessageResponse
)
from app.services.order_service import OrderService
from app.models.order import OrderStatus

router = APIRouter(prefix="/api/v1/orders", tags=["Orders"])


@router.post(
    "",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new order"
)
async def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Create a new order.
    
    Validates user exists before creating order.
    
    - **user_id**: ID of user placing the order
    - **items**: List of items (product_name, quantity, price)
    - **notes**: Optional order notes
    """
    created_order = await OrderService.create_order(db, order)
    return created_order


@router.get(
    "",
    response_model=OrderListResponse,
    summary="Get all orders"
)
def get_orders(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    user_id: Optional[int] = Query(None),
    status: Optional[OrderStatus] = Query(None),
    db: Session = Depends(get_db)
) -> OrderListResponse:
    """
    Get list of orders with optional filtering.
    
    - **skip**: Number of orders to skip
    - **limit**: Maximum orders to return
    - **user_id**: Filter by user ID
    - **status**: Filter by order status
    """
    orders, total = OrderService.get_orders(db, skip, limit, user_id, status)
    
    return OrderListResponse(
        orders=orders,
        total=total,
        skip=skip,
        limit=limit
    )


@router.get(
    "/{order_id}",
    response_model=OrderResponse,
    summary="Get order by ID"
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Get a specific order by ID.
    
    - **order_id**: Order identifier
    """
    order = OrderService.get_order(db, order_id)
    return order


@router.get(
    "/user/{user_id}",
    response_model=OrderListResponse,
    summary="Get orders by user"
)
def get_orders_by_user(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
) -> OrderListResponse:
    """
    Get all orders for a specific user.
    
    - **user_id**: User identifier
    - **skip**: Number to skip
    - **limit**: Maximum to return
    """
    orders, total = OrderService.get_orders_by_user(db, user_id, skip, limit)
    
    return OrderListResponse(
        orders=orders,
        total=total,
        skip=skip,
        limit=limit
    )


@router.put(
    "/{order_id}",
    response_model=OrderResponse,
    summary="Update order"
)
def update_order(
    order_id: int,
    order_update: OrderUpdate,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Update order information.
    
    - **order_id**: Order to update
    - **status**: New status (optional)
    - **notes**: New notes (optional)
    """
    updated_order = OrderService.update_order(db, order_id, order_update)
    return updated_order


@router.patch(
    "/{order_id}/status",
    response_model=OrderResponse,
    summary="Update order status"
)
def update_order_status(
    order_id: int,
    status_update: OrderStatusUpdate,
    db: Session = Depends(get_db)
) -> OrderResponse:
    """
    Update order status only.
    
    - **order_id**: Order to update
    - **status**: New status (pending, processing, shipped, delivered, cancelled)
    """
    updated_order = OrderService.update_order_status(db, order_id, status_update.status)
    return updated_order


@router.delete(
    "/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete order"
)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete an order permanently.
    
    - **order_id**: Order to delete
    """
    OrderService.delete_order(db, order_id)
    return None


@router.get(
    "/statistics/summary",
    summary="Get order statistics"
)
def get_statistics(
    db: Session = Depends(get_db)
) -> dict:
    """
    Get order statistics including counts by status and total revenue.
    """
    return OrderService.get_order_statistics(db)
