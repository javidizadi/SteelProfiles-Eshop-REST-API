from sqlalchemy import (NUMERIC, Column, DateTime, Enum, ForeignKey, Integer,
                        Table, Text, func)
from sqlalchemy.orm import relationship

from database.db import TableBase

from .order import Order_Status

attachment_CustomOrder = Table(
    "attach_custom_order",
    TableBase.metadata,
    Column("attachment_id", ForeignKey("attachments.id")),
    Column("custom_order_id", ForeignKey("custom_orders.id")),
)


class CustomOrder(TableBase):
    __tablename__ = "custom_orders"
    id = Column(Integer, nullable=False, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now())
    order_status = Column(Enum(Order_Status), nullable=False)
    price_rial = Column(NUMERIC(20, 2), nullable=True)

    items = relationship("CustomOrderItem")
    attachments = relationship("Attachment", secondary="attach_custom_order")
