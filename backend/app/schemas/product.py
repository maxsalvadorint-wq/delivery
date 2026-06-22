from decimal import Decimal

from pydantic import BaseModel


class ProductBase(BaseModel):
    name: str
    description: str | None = None
    price: Decimal
    image_url: str | None = None
    category: str | None = None
    is_available: bool = True


class ProductCreate(ProductBase):
    restaurant_id: int


class ProductOut(ProductBase):
    id: int
    restaurant_id: int

    class Config:
        from_attributes = True
