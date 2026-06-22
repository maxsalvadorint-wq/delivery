from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.order import OrderCreate, OrderOut, OrderStatusUpdate
from app.services.order_service import create_order, list_orders, update_order_status


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/", response_model=list[OrderOut])
def index(db: Session = Depends(get_db)):
    return list_orders(db)


@router.post("/", response_model=OrderOut)
def store(order: OrderCreate, db: Session = Depends(get_db)):
    return create_order(db, order)


@router.patch("/{order_id}/status", response_model=OrderOut)
def update_status(order_id: int, payload: OrderStatusUpdate, db: Session = Depends(get_db)):
    return update_order_status(db, order_id, payload.status)
