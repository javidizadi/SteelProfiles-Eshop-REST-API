from typing import TYPE_CHECKING

from sqlalchemy import NUMERIC, ForeignKey, Integer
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
    amount: Mapped[float] = mapped_column(NUMERIC(10, 2), nullable=False)
    price_rial: Mapped[float] = mapped_column(NUMERIC(20, 2), nullable=False)

    order: Mapped["Order"] = relationship(back_populates="order_items")
