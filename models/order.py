import enum
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Enum, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .order_item import OrderItem
    from .payment import Payment
    from .shipment_address import ShipmentAddress
    from .user import User


class Order_Status(enum.Enum):
    Paid = "paid"
    NotPaid = "notpaid"
    WaitForConfirm = "waitforconfirm"
    Canceled = "canceled"


class Order(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    payment_id: Mapped[int] = mapped_column(
        ForeignKey("payment.id", ondelete="SET NULL"), nullable=True
    )
    address_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("shipment_address.id", ondelete="SET NULL"), nullable=True
    )
    description: Mapped[Optional[str]] = mapped_column(String(1023))
    total_price_rial: Mapped[Optional[int]] = mapped_column(Integer())
    order_status: Mapped[Order_Status] = mapped_column(
        Enum(Order_Status), nullable=False
    )

    payment: Mapped["Payment"] = relationship()
    order_items: Mapped[List["OrderItem"]] = relationship(
        back_populates="order"
    )
    user: Mapped["User"] = relationship(back_populates="orders")
    address: Mapped["ShipmentAddress"] = relationship()

