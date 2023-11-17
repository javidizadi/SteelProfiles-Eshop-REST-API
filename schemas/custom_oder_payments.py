from schemas.payment import (
    PaymentBase,
    PaymentCreate,
    PaymentInDBBase,
    PaymentUpdate,
)


class CustomOrderPaymentBase(PaymentBase):
    pass


class CustomOrderPaymentCreate(PaymentCreate):
    pass


class CustomOrderPaymentUpdate(PaymentUpdate):
    pass


class CustomOrderPaymentInDBBase(PaymentInDBBase):
    custom_order_id: int
    order_id: None = None


class CustomOrderPaymentInDB(PaymentInDBBase):
    pass


class CustomOrderPayment(PaymentInDBBase):
    pass
