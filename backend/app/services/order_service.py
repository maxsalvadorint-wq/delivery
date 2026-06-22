from decimal import Decimal

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.order import Order, OrderItem
from app.models.product import Product
from app.schemas.order import OrderCreate


def list_orders(db: Session):
    return db.query(Order).order_by(Order.created_at.desc()).all()


def create_order(db: Session, order: OrderCreate):
    if not order.items:
        raise HTTPException(status_code=400, detail="El pedido debe tener productos")

    product_ids = [item.product_id for item in order.items]
    products = db.query(Product).filter(Product.id.in_(product_ids)).all()
    products_by_id = {product.id: product for product in products}

    total = Decimal("0.00")
    db_items = []

    for item in order.items:
        product = products_by_id.get(item.product_id)
        if not product:
            raise HTTPException(status_code=404, detail=f"Producto {item.product_id} no encontrado")

        if product.restaurant_id != order.restaurant_id:
            raise HTTPException(status_code=400, detail="Todos los productos deben pertenecer al restaurante")

        if item.quantity <= 0:
            raise HTTPException(status_code=400, detail="La cantidad debe ser mayor a cero")

        unit_price = Decimal(product.price)
        subtotal = unit_price * item.quantity
        total += subtotal

        db_items.append(
            OrderItem(
                product_id=product.id,
                quantity=item.quantity,
                unit_price=unit_price,
                subtotal=subtotal,
            )
        )

    db_order = Order(
        restaurant_id=order.restaurant_id,
        customer_id=order.customer_id,
        customer_name=order.customer_name,
        customer_phone=order.customer_phone,
        delivery_address=order.delivery_address,
        notes=order.notes,
        total=total,
        items=db_items,
    )

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    return db_order


def update_order_status(db: Session, order_id: int, status: str):
    db_order = db.query(Order).filter(Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    db_order.status = status
    db.commit()
    db.refresh(db_order)

    return db_order
