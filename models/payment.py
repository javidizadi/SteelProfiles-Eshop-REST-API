from datetime import datetime
from enum import Enum as EnumBase
from typing import TYPE_CHECKING, Optional

from sqlalchemy import (
    NUMERIC,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.event import listens_for
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base

if TYPE_CHECKING:
    from .order import Order


class Payment_Status(EnumBase):
    Pending = "pending"
    Done = "done"
    Error = "error"


class Payment(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    order_id: Mapped[int] = mapped_column(
        ForeignKey("order.id"), nullable=False
    )
    authority_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), nullable=False
    )
    amount_toman: Mapped[float] = mapped_column(NUMERIC(20, 2), nullable=False)
    ref_id: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    status_code: Mapped[int] = mapped_column(Integer, nullable=False)
    payment_status: Mapped[Payment_Status] = mapped_column(
        Enum(Payment_Status), server_default="Pending"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    order: Mapped["Order"] = relationship(back_populates="payments")


@listens_for(Payment, "before_update")
def update_updated_at(mapper, connection, target):
    target.updated_at = func.now()
