"""
Order Service Business Logic
"""

from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi import HTTPException, status
import logging

from app.models.order import Order, OrderItem, OrderStatus
from app.schemas.order import OrderCreate, OrderUpdate
from app.clients.user_client import user_service_client

logger = logging.getLogger(__name__)


class OrderService:
    """Service class for order operations"""
    
    @staticmethod
    async def create_order(db: Session, order_data: OrderCreate) -> Order:
        """
        Create a new order.
        
        Validates user exists via User Service before creating order.
        
        Args:
            db: Database session
            order_data: Order creation data
            
        Returns:
            Created order
            
        Raises:
            HTTPException: If user doesn't exist or validation fails
        """
        # Validate user exists through User Service
        logger.info(f"Validating user {order_data.user_id} via User Service")
        
        user_exists = await user_service_client.validate_user(order_data.user_id)
        
        if not user_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"User with id {order_data.user_id} does not exist"
            )
        
        # Calculate total amount
        total_amount = sum(
            item.quantity * item.price 
            for item in order_data.items
        )
        
        # Create order
        order = Order(
            user_id=order_data.user_id,
            notes=order_data.notes,
            total_amount=total_amount,
            status=OrderStatus.PENDING
        )
        
        db.add(order)
        db.flush()  # Get order.id
        
        # Create order items
        for item_data in order_data.items:
            subtotal = item_data.quantity * item_data.price
            
            order_item = OrderItem(
                order_id=order.id,
                product_name=item_data.product_name,
                quantity=item_data.quantity,
                price=item_data.price,
                subtotal=subtotal
            )
            db.add(order_item)
        
        db.commit()
        db.refresh(order)
        
        logger.info(f"Created order {order.id} for user {order_data.user_id}")
        
        return order
    
    @staticmethod
    def get_order(db: Session, order_id: int) -> Order:
        """
        Get order by ID.
        
        Args:
            db: Database session
            order_id: Order ID
            
        Returns:
            Order object
            
        Raises:
            HTTPException: If order not found
        """
        order = db.query(Order).filter(Order.id == order_id).first()
        
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order with id {order_id} not found"
            )
        
        return order
    
    @staticmethod
    def get_orders(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        user_id: Optional[int] = None,
        status: Optional[OrderStatus] = None
    ) -> tuple[List[Order], int]:
        """
        Get list of orders.
        
        Args:
            db: Database session
            skip: Number to skip
            limit: Maximum to return
            user_id: Filter by user ID
            status: Filter by status
            
        Returns:
            Tuple of (orders list, total count)
        """
        query = db.query(Order)
        
        if user_id is not None:
            query = query.filter(Order.user_id == user_id)
        
        if status is not None:
            query = query.filter(Order.status == status)
        
        total = query.count()
        orders = query.order_by(Order.created_at.desc()).offset(skip).limit(limit).all()
        
        return orders, total
    
    @staticmethod
    def get_orders_by_user(
        db: Session,
        user_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> tuple[List[Order], int]:
        """Get all orders for a specific user"""
        return OrderService.get_orders(db, skip, limit, user_id=user_id)
    
    @staticmethod
    def update_order(db: Session, order_id: int, order_data: OrderUpdate) -> Order:
        """
        Update order.
        
        Args:
            db: Database session
            order_id: Order ID
            order_data: Update data
            
        Returns:
            Updated order
        """
        order = OrderService.get_order(db, order_id)
        
        update_data = order_data.model_dump(exclude_unset=True)
        
        for field, value in update_data.items():
            setattr(order, field, value)
        
        db.commit()
        db.refresh(order)
        
        logger.info(f"Updated order {order_id}")
        
        return order
    
    @staticmethod
    def update_order_status(db: Session, order_id: int, new_status: OrderStatus) -> Order:
        """
        Update order status.
        
        Args:
            db: Database session
            order_id: Order ID
            new_status: New status
            
        Returns:
            Updated order
        """
        order = OrderService.get_order(db, order_id)
        order.status = new_status
        
        db.commit()
        db.refresh(order)
        
        logger.info(f"Updated order {order_id} status to {new_status.value}")
        
        return order
    
    @staticmethod
    def delete_order(db: Session, order_id: int) -> None:
        """
        Delete order.
        
        Args:
            db: Database session
            order_id: Order ID
        """
        order = OrderService.get_order(db, order_id)
        db.delete(order)
        db.commit()
        
        logger.info(f"Deleted order {order_id}")
    
    @staticmethod
    def get_order_statistics(db: Session) -> dict:
        """Get order statistics"""
        total_orders = db.query(Order).count()
        
        by_status = {}
        for status in OrderStatus:
            count = db.query(Order).filter(Order.status == status).count()
            by_status[status.value] = count
        
        total_revenue = db.query(Order).filter(
            Order.status != OrderStatus.CANCELLED
        ).with_entities(func.sum(Order.total_amount)).scalar() or 0.0
        
        from sqlalchemy import func
        
        return {
            "total_orders": total_orders,
            "by_status": by_status,
            "total_revenue": round(total_revenue, 2)
        }
