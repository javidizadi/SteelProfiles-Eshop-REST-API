from typing import Annotated
from pydantic import BaseModel, Field, PositiveInt
from uuid import UUID
from enum import Enum
from datetime import datetime


class PaymentStatusEnum(str, Enum):
    Pending = 'Pending'
    Success = 'Success'
    Failed = 'Failed'


class PaymentBase(BaseModel):
    order_id: PositiveInt
    authority_id: UUID
    amount_toman: Annotated[float, Field(ge=0)]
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

    class Config:
        orm_mode = True
