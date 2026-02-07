"""
Order Service Pydantic Schemas
"""

from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from datetime import datetime
from app.models.order import OrderStatus


class OrderItemBase(BaseModel):
    """Base order item schema"""
    product_name: str = Field(..., min_length=1, max_length=200)
    quantity: int = Field(..., ge=1)
    price: float = Field(..., ge=0)


class OrderItemCreate(OrderItemBase):
    """Schema for creating order item"""
    pass


class OrderItemResponse(OrderItemBase):
    """Schema for order item response"""
    id: int
    subtotal: float
    
    model_config = ConfigDict(from_attributes=True)


class OrderBase(BaseModel):
    """Base order schema"""
    user_id: int = Field(..., description="ID of user placing the order")
    notes: Optional[str] = Field(None, description="Additional notes")


class OrderCreate(OrderBase):
    """Schema for creating an order"""
    items: List[OrderItemCreate] = Field(..., min_length=1, description="List of items to order")


class OrderUpdate(BaseModel):
    """Schema for updating an order"""
    status: Optional[OrderStatus] = None
    notes: Optional[str] = None


class OrderStatusUpdate(BaseModel):
    """Schema for updating order status"""
    status: OrderStatus


class OrderResponse(OrderBase):
    """Schema for order response"""
    id: int
    status: OrderStatus
    total_amount: float
    items: List[OrderItemResponse]
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class OrderWithUserResponse(OrderResponse):
    """Schema for order response with user details"""
    user_email: Optional[str] = None
    user_name: Optional[str] = None


class OrderListResponse(BaseModel):
    """Schema for list of orders"""
    orders: List[OrderResponse]
    total: int
    skip: int
    limit: int


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    service: str
    timestamp: datetime
    user_service_status: Optional[str] = None


class MessageResponse(BaseModel):
    """Generic message response"""
    message: str
