from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field

from models.payment import Payment_Status


class PaymentBase(BaseModel):
    authority: str | None
    price_rial: int | None
    ref_id: str | None
    status_code: int | None
    status: Payment_Status | None


class PaymentCreate(BaseModel):
    authority: Annotated[str, Field(max_length=40)]
    price_rial: Annotated[int, Field(gt=0)]
    description: Annotated[str, Field(max_length=500)]


class PaymentUpdate(BaseModel):
    ref_id: Annotated[str | None, Field(max_length=64)]
    status_code: Annotated[int, Field()]
    status: Annotated[Payment_Status, Field()]
    card_num_masked: Annotated[str | None, Field(max_length=16)]
    card_num_sha256: Annotated[str | None, Field(max_length=64)]


class Payment(PaymentBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
