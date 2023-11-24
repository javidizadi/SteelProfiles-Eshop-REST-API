import enum
from typing import TYPE_CHECKING, Optional

from sqlalchemy import NUMERIC, Enum, ForeignKey, Integer
from sqlalchemy.orm import Mapped, Relationship, mapped_column

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .custom_order import CustomOrder


class ProductShape(enum.Enum):
    Rectangle = "rectangle"
    Circle = "circle"


class CustomOrderItem(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    custom_order_id: Mapped[int] = mapped_column(
        ForeignKey("custom_order.id", ondelete="CASCADE"), nullable=False
    )
    shape: Mapped["ProductShape"] = mapped_column(
        Enum(ProductShape), nullable=False
    )
    width_cm: Mapped[Optional[float]] = mapped_column(NUMERIC(10, 2))
    height_cm: Mapped[Optional[float]] = mapped_column(NUMERIC(10, 2))
    diameter_cm: Mapped[Optional[float]] = mapped_column(NUMERIC(10, 2))
    tickness_mm: Mapped[float] = mapped_column(NUMERIC(5, 2), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    price_rial: Mapped[Optional[float]] = mapped_column(NUMERIC(20, 2))

    custom_order: Mapped["CustomOrder"] = Relationship(back_populates="items")
