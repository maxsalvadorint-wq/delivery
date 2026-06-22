from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.product import ProductCreate, ProductOut
from app.services.product_service import create_product, list_products_by_restaurant


router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/restaurant/{restaurant_id}", response_model=list[ProductOut])
def index_by_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    return list_products_by_restaurant(db, restaurant_id)


@router.post("/", response_model=ProductOut)
def store(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, product)
