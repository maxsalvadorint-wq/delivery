from pydantic import BaseModel


class RestaurantBase(BaseModel):
    name: str
    slug: str
    description: str | None = None
    address: str | None = None
    city: str | None = None
    phone: str | None = None
    logo_url: str | None = None
    cover_url: str | None = None


class RestaurantCreate(RestaurantBase):
    owner_id: int | None = None


class RestaurantOut(RestaurantBase):
    id: int
    owner_id: int | None
    is_active: bool

    class Config:
        from_attributes = True
