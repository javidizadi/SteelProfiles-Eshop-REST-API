from enum import Enum as EnumBase
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CHAR, Column, Enum, ForeignKey, Integer, String, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .user import User


class Payment_Status(EnumBase):
    Pending = "pending"
    Done = "done"
    Error = "Error"


order_payment = Table(
    "order_payment",
    Base.metadata,  # type: ignore
    Column("payment_id", ForeignKey("payment.id", ondelete="CASCADE")),
    Column("order_id", ForeignKey("order.id", ondelete="CASCADE")),
)

custom_order_payment = Table(
    "custom_order_payment",
    Base.metadata,  # type: ignore
    Column("payment_id", ForeignKey("payment.id", ondelete="CASCADE")),
    Column(
        "custom_order_id", ForeignKey("custom_order.id", ondelete="CASCADE")
    ),
)


class Payment(Base, TimeAttr):
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    authority: Mapped[str] = mapped_column(CHAR(50), nullable=False)
    ref_id: Mapped[Optional[str]] = mapped_column(CHAR(64), nullable=True)
    price_rial: Mapped[int] = mapped_column(Integer(), nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    card_num_masked: Mapped[Optional[str]] = mapped_column(
        CHAR(16), nullable=True
    )
    card_num_sha256: Mapped[Optional[str]] = mapped_column(
        CHAR(64), nullable=True
    )
    status: Mapped[Payment_Status] = mapped_column(
        Enum(Payment_Status), server_default="Pending", nullable=False
    )
    status_code: Mapped[Optional[int]] = mapped_column(
        Integer(), nullable=True
    )

    user: Mapped["User"] = relationship(back_populates="payments")
