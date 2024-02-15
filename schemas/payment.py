from datetime import datetime
from enum import Enum
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, Field, PositiveInt


class PaymentStatusEnum(str, Enum):
    Pending = "Pending"
    Success = "Success"
    Failed = "Failed"


class PaymentBase(BaseModel):
    order_id: PositiveInt
    authority_id: UUID
    amount_rial: Annotated[int, Field(ge=0)]
    ref_id: Annotated[str | None, Field(max_length=64)] = None
    status_code: int
    payment_status: PaymentStatusEnum


class PaymentCreate(PaymentBase):
    pass


class PaymentUpdate(PaymentBase):
    pass


class Payment(PaymentBase):
    id: PositiveInt
    created_at: datetime
    updated_at: datetime
