from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field

from models.payment import Payment_Status


class PaymentBase(BaseModel):
    authority_id: str | None = None
    amount_toman: float | None = None
    ref_id: str | None = None
    status_code: int | None = None
    payment_status: Payment_Status | None = None


class PaymentCreate(PaymentBase):
    authority_id: Annotated[
        str,
        Field(max_length=36, min_length=36),
    ]
    amount_toman: Annotated[float, Field(ge=0)]
    ref_id: Annotated[str | None, Field(max_length=64)] = None
    status_code: int
    payment_status: Payment_Status = Payment_Status.Pending


class PaymentUpdate(PaymentBase):
    authority_id: Annotated[
        str | None,
        Field(max_length=36, min_length=36),
    ] = None
    amount_toman: Annotated[float | None, Field(ge=0)] = None
    ref_id: Annotated[str | None, Field(max_length=64)] = None


class PaymentInDBBase(PaymentBase):
    id: int
    order_id: int
    authority_id: str
    amount_toman: float
    status_code: int
    payment_status: Payment_Status

    class Config:
        from_attributes = True


class PaymentInDB(PaymentInDBBase):
    created_at: datetime
    updated_at: datetime


class Payment(PaymentInDBBase):
    pass
