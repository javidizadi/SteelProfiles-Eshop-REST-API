from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import (NUMERIC, DateTime, Enum, FetchedValue, ForeignKey,
                        Integer, Text, func)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base
from models.shipment_address import ShipmentAddress

if TYPE_CHECKING:
    from .attachment import Attachment
    from .custom_order_item import CustomOrderItem
    from .order import Order_Status
    from .user import User


class Attachment_CustomOrder(Base):
    attachment_id: Mapped[int] = mapped_column(
        ForeignKey("attachment.id"), nullable=False
    )
    custom_order_id: Mapped[int] = mapped_column(
        ForeignKey("customorder.id"), nullable=False
    )


class CustomOrder(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    address_id: Mapped[int] = mapped_column(ForeignKey("shipmentaddress.id"))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        onupdate=func.now(),
        server_default=FetchedValue(),
        server_onupdate=FetchedValue(),
    )
    order_status: Mapped["Order_Status"] = mapped_column(
        Enum(Order_Status), nullable=False
    )
    price_rial: Mapped[Optional[float]] = mapped_column(
        NUMERIC(20, 2), nullable=True
    )

    items: Mapped[List["CustomOrderItem"]] = relationship(
        back_populates="custom_order"
    )
    attachments: Mapped[Optional[List["Attachment"]]] = relationship(
        secondary="Attachment_CustomOrder"
    )
    user: Mapped["User"] = relationship(back_populates="custom_orders")
    address: Mapped["ShipmentAddress"] = relationship()
