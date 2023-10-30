from pydantic import BaseModel, PositiveInt


class OrderItemBase(BaseModel):
    order_id: PositiveInt
    product_id: PositiveInt
    quantity: PositiveInt


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemUpdate(OrderItemBase):
    pass


class OrderItem(OrderItemBase):
    id: PositiveInt

    class Config:
        orm_mode = True
