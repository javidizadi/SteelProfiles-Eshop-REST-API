from typing import TYPE_CHECKING, Optional

from sqlalchemy import NUMERIC, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from database.base_class import Base


if TYPE_CHECKING:
    from .product import Product


class Discount(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id"), nullable=False)
    discount_rial: Mapped[Optional[float]] = mapped_column(
        NUMERIC(20, 2), nullable=True
    )
