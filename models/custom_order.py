from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import (
    NUMERIC,
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    Table,
    Text,
    func,
)
from sqlalchemy.event import listens_for
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base

from .order import Order_Status

if TYPE_CHECKING:
    from .attachment import Attachment
    from .custom_order_item import CustomOrderItem
    from .shipment_address import ShipmentAddress
    from .user import User

attachment_customorder = Table(
    "attachment_customorder",
    Base.metadata,  # type: ignore
    Column("attachment_id", ForeignKey("attachment.id")),
    Column("customorder_id", ForeignKey("customorder.id")),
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
        server_default=func.now(),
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
        secondary=attachment_customorder
    )
    user: Mapped["User"] = relationship(back_populates="custom_orders")
    address: Mapped["ShipmentAddress"] = relationship()


@listens_for(CustomOrder, "before_update")
def update_updated_at(mapper, connection, target):
    target.updated_at = func.now()
