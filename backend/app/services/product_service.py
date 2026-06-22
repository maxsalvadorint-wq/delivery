from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate


def list_products_by_restaurant(db: Session, restaurant_id: int):
    return (
        db.query(Product)
        .filter(Product.restaurant_id == restaurant_id)
        .filter(Product.is_available.is_(True))
        .all()
    )


def create_product(db: Session, product: ProductCreate):
    db_product = Product(**product.model_dump())

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product
