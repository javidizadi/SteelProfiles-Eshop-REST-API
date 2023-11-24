from typing import TYPE_CHECKING, Optional

from sqlalchemy import NUMERIC, Boolean, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .order import Order


class OrderItem(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    order_id: Mapped[int] = mapped_column(
        ForeignKey("order.id", ondelete="CASCADE")
    )
    product_id: Mapped[int] = mapped_column(
        ForeignKey("product.id", ondelete="SET NULL"), nullable=False
    )
    by_length: Mapped[bool] = mapped_column(Boolean, server_default="false")
    length_m: Mapped[Optional[float]] = mapped_column(
        NUMERIC(6, 2), nullable=True
    )
    quantity: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    price_rial: Mapped[float] = mapped_column(NUMERIC(20, 2), nullable=False)

    order: Mapped["Order"] = relationship(back_populates="order_items")
