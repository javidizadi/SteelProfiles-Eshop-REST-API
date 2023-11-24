from typing import TYPE_CHECKING

from sqlalchemy import NUMERIC, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base

if TYPE_CHECKING:
    from .product import Product


class ProfilSpec:
    product_id: Mapped[int] = mapped_column(
        ForeignKey("product.id", ondelete="SET NULL"),
        unique=True,
        nullable=True,
    )
    thickness_mm: Mapped[float] = mapped_column(NUMERIC(5, 2), nullable=False)
    length_cm: Mapped[float] = mapped_column(NUMERIC(5, 2), nullable=False)
    width_cm: Mapped[float] = mapped_column(NUMERIC(5, 2), nullable=False)


class ProfilSpecByLength(ProfilSpec, Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    linear_density_kg_m: Mapped[float] = mapped_column(
        NUMERIC(10, 2), nullable=False
    )

    product: Mapped["Product"] = relationship()


class ProfilSpecByBranch(ProfilSpec, Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    branch_length_m: Mapped[float] = mapped_column(
        NUMERIC(5, 2), nullable=False
    )
    branch_mass_kg: Mapped[float] = mapped_column(
        NUMERIC(5, 2), nullable=False
    )

    product: Mapped["Product"] = relationship()
