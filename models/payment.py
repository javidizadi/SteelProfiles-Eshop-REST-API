from enum import Enum as EnumBase
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CHAR, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .user import User


class Payment_Status(EnumBase):
    Pending = "pending"
    Done = "done"
    Error = "error"


class PaymentAssociationTableBase:
    payment_id: Mapped[int] = mapped_column(
        ForeignKey("payment.id", ondelete="CASCADE"),
        primary_key=True,
    )


class OrderPayment(PaymentAssociationTableBase, Base):
    order_id: Mapped[int] = mapped_column(
        ForeignKey("order.id", ondelete="CASCADE")
    )


class CustomOrderPayment(PaymentAssociationTableBase, Base):
    custom_order_id: Mapped[int] = mapped_column(
        ForeignKey("custom_order.id", ondelete="CASCADE")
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
