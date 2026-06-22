"""
========================================
ORDER SYSTEM - DELIVERY CORE
========================================

Este módulo maneja el sistema de pedidos:

- Order (cabecera del pedido)
- OrderItem (detalle del pedido)

Arquitectura:
User → Restaurant → Product → Order → OrderItems
========================================
"""

from datetime import datetime, timezone
from enum import Enum

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text
)
from sqlalchemy.orm import relationship

from app.db.base import Base


# =========================
# ORDER STATUS ENUM
# =========================
class OrderStatus(str, Enum):
    """
    Estados válidos del pedido en el sistema.
    Controla el flujo completo del delivery.
    """
    PENDING = "pending"         # Pedido creado
    ACCEPTED = "accepted"       # Restaurante acepta
    PREPARING = "preparing"     # En preparación
    ON_THE_WAY = "on_the_way"   # En camino
    DELIVERED = "delivered"     # Entregado
    CANCELLED = "cancelled"     # Cancelado


# =========================
# ORDER (CABECERA)
# =========================
class Order(Base):
    __tablename__ = "orders"

    # ---------------------
    # PRIMARY KEY
    # ---------------------
    id = Column(Integer, primary_key=True, index=True)

    # ---------------------
    # RELACIONES
    # ---------------------
    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.id"),
        nullable=False
    )

    customer_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    # ---------------------
    # CUSTOMER SNAPSHOT
    # (para pedidos sin login o historial estable)
    # ---------------------
    customer_name = Column(String, nullable=False)
    customer_phone = Column(String, nullable=False)

    # ---------------------
    # DELIVERY INFO
    # ---------------------
    delivery_address = Column(String, nullable=False)
    notes = Column(Text, nullable=True)

    # ---------------------
    # ORDER STATUS
    # ---------------------
    status = Column(
        String,
        default=OrderStatus.PENDING.value,
        nullable=False,
        index=True
    )

    # ---------------------
    # TOTAL AMOUNT
    # ---------------------
    total = Column(Numeric(10, 2), nullable=False)

    # ---------------------
    # METADATA
    # ---------------------
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    # =========================
    # RELATIONSHIPS
    # =========================
    restaurant = relationship("Restaurant", back_populates="orders")
    customer = relationship("User", back_populates="orders")

    items = relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete-orphan"
    )


# =========================
# ORDER ITEM (DETALLE)
# =========================
class OrderItem(Base):
    __tablename__ = "order_items"

    # ---------------------
    # PRIMARY KEY
    # ---------------------
    id = Column(Integer, primary_key=True, index=True)

    # ---------------------
    # RELACIONES
    # ---------------------
    order_id = Column(
        Integer,
        ForeignKey("orders.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    # ---------------------
    # PRODUCT SNAPSHOT
    # ---------------------
    quantity = Column(Integer, nullable=False)

    unit_price = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)

    # ---------------------
    # RELATIONSHIPS
    # ---------------------
    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")