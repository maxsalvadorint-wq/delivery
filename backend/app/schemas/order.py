from decimal import Decimal

from pydantic import BaseModel


class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    restaurant_id: int
    customer_id: int | None = None
    customer_name: str
    customer_phone: str
    delivery_address: str
    notes: str | None = None
    items: list[OrderItemCreate]


class OrderItemOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    class Config:
        from_attributes = True


class OrderOut(BaseModel):
    id: int
    restaurant_id: int
    customer_id: int | None
    customer_name: str
    customer_phone: str
    delivery_address: str
    notes: str | None
    status: str
    total: Decimal
    items: list[OrderItemOut]

    class Config:
        from_attributes = True


class OrderStatusUpdate(BaseModel):
    status: str
