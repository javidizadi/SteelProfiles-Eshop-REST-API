from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import NUMERIC, Enum, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr
from models.payment import custom_order_payment

from .order import Order_Status

if TYPE_CHECKING:
    from .attachment import CustomOrderAttachment
    from .custom_order_item import CustomOrderItem
    from .payment import Payment
    from .shipment_address import ShipmentAddress
    from .user import User


class CustomOrder(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    address_id: Mapped[int] = mapped_column(
        ForeignKey("shipment_address.id", ondelete="SET NULL"), nullable=True
    )
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    order_status: Mapped["Order_Status"] = mapped_column(
        Enum(Order_Status), nullable=False
    )
    price_rial: Mapped[Optional[float]] = mapped_column(
        NUMERIC(20, 2), nullable=True
    )

    items: Mapped[List["CustomOrderItem"]] = relationship(
        back_populates="custom_order"
    )
    attachments: Mapped[
        Optional[List["CustomOrderAttachment"]]
    ] = relationship(back_populates="custom_order")
    user: Mapped["User"] = relationship(back_populates="custom_orders")
    address: Mapped["ShipmentAddress"] = relationship()
    payments: Mapped[List["Payment"]] = relationship(
        secondary=custom_order_payment
    )
