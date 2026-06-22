from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.restaurant import RestaurantCreate, RestaurantOut
from app.services.restaurant_service import (
    create_restaurant,
    get_restaurant_by_slug,
    list_restaurants,
)


router = APIRouter(prefix="/restaurants", tags=["Restaurants"])


@router.get("/", response_model=list[RestaurantOut])
def index(db: Session = Depends(get_db)):
    return list_restaurants(db)


@router.get("/{slug}", response_model=RestaurantOut)
def show(slug: str, db: Session = Depends(get_db)):
    restaurant = get_restaurant_by_slug(db, slug)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurante no encontrado")

    return restaurant


@router.post("/", response_model=RestaurantOut)
def store(restaurant: RestaurantCreate, db: Session = Depends(get_db)):
    existing_restaurant = get_restaurant_by_slug(db, restaurant.slug)
    if existing_restaurant:
        raise HTTPException(status_code=400, detail="Slug ya registrado")

    return create_restaurant(db, restaurant)
