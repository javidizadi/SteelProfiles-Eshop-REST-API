import enum
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Enum, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

from .payment import order_payment

if TYPE_CHECKING:
    from .order_item import OrderItem
    from .payment import Payment
    from .shipment_address import ShipmentAddress
    from .user import User


class Order_Status(enum.Enum):
    Delivered = "Delivered"
    Pending = "Pending"
    Canceled = "Canceled"


class Order(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    address_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("shipment_address.id", ondelete="SET NULL"), nullable=True
    )
    description: Mapped[Optional[str]] = mapped_column(String(1023))
    total_price_rial: Mapped[Optional[float]] = mapped_column(Numeric(20, 2))
    order_status: Mapped[Order_Status] = mapped_column(
        Enum(Order_Status), nullable=False
    )

    payments: Mapped[List["Payment"]] = relationship(secondary=order_payment)
    order_items: Mapped[List["OrderItem"]] = relationship(
        back_populates="order"
    )
    user: Mapped["User"] = relationship(back_populates="orders")
    address: Mapped["ShipmentAddress"] = relationship()
