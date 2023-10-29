from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, Numeric, String, func
from sqlalchemy.orm import relationship
import enum

from database.db import TableBase


class Order_Status(enum.Enum):
    Delivered = 'delivered'
    Pending = 'pending'
    Canceled = 'canceled'


class Order(TableBase):
    __tablename__ = 'orders'
    id = Column(Integer, nullable=False, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    description = Column(String(1023), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now())
    total_price_rial = Column(Numeric(20, 2), nullable=True)
    order_status = Column(Enum(Order_Status), nullable=False)
    order_items = relationship("OrderItem")
    payments = relationship("Payment")
