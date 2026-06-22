from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import relationship

from app.db.base import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.id"),
        nullable=False
    )

    name = Column(String, index=True, nullable=False)

    description = Column(Text, nullable=True)

    price = Column(
        Numeric(10, 2),
        nullable=False
    )

    image_url = Column(String, nullable=True)

    # Categoría simple para MVP
    category = Column(
        String,
        index=True,
        nullable=True
    )

    is_available = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    restaurant = relationship(
        "Restaurant",
        back_populates="products"
    )

    order_items = relationship(
        "OrderItem",
        back_populates="product"
    )