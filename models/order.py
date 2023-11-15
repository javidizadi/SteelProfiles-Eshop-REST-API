import enum
from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import (
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    Numeric,
    String,
    func,
)
from sqlalchemy.event import listens_for
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base

if TYPE_CHECKING:
    from .order_item import OrderItem
    from .payment import Payment
    from .shipment_address import ShipmentAddress
    from .user import User


class Order_Status(enum.Enum):
    Delivered = "delivered"
    Pending = "pending"
    Canceled = "canceled"


class Order(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    address_id: Mapped[int] = mapped_column(ForeignKey("shipmentaddress.id"))
    description: Mapped[Optional[str]] = mapped_column(String(1023))
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
    )
    total_price_rial: Mapped[Optional[float]] = mapped_column(Numeric(20, 2))
    order_status: Mapped[Order_Status] = mapped_column(
        Enum(Order_Status), nullable=False
    )

    payments: Mapped[List["Payment"]] = relationship(back_populates="order")
    order_items: Mapped[List["OrderItem"]] = relationship(
        back_populates="order"
    )
    user: Mapped["User"] = relationship(back_populates="orders")
    address: Mapped["ShipmentAddress"] = relationship()


@listens_for(Order, "before_update")
def update_updated_at(mapper, connection, target):
    target.updated_at = func.now()
