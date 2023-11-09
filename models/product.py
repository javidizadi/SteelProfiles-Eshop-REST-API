from typing import TYPE_CHECKING, Optional

from sqlalchemy import NUMERIC, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base

if TYPE_CHECKING:
    from models.provider import Provider


class Product(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    description: Mapped[Optional[str]] = mapped_column(String(600))
    price_rial: Mapped[Optional[float]] = mapped_column(NUMERIC(20, 2))
    sub_category_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("sub_category.id"), nullable=False
    )
    provider_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("provider.id"), nullable=False
    )

    provider: Mapped["Provider"] = relationship(back_populates="products")
