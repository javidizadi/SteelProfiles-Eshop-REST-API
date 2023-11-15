from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base

if TYPE_CHECKING:
    from .custom_order import CustomOrder
    from .order import Order
    from .shipment_address import ShipmentAddress


class User(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    phone: Mapped[str] = mapped_column(
        String(20), unique=True, index=True, nullable=False
    )
    email: Mapped[Optional[str]] = mapped_column(String(200), index=True)
    hashed_password: Mapped[str] = mapped_column(String(97), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), server_default="true")
    is_deleted: Mapped[bool] = mapped_column(Boolean(), server_default="false")
    is_superuser: Mapped[bool] = mapped_column(
        Boolean(), server_default="false"
    )

    orders: Mapped[List["Order"]] = relationship(back_populates="user")
    custom_orders: Mapped[List["CustomOrder"]] = relationship(
        back_populates="user"
    )
    addresses: Mapped[List["ShipmentAddress"]] = relationship(
        back_populates="user"
    )


@listens_for(User, "before_update")
def update_updated_at(mapper, connection, target):
    target.updated_at = func.now()
