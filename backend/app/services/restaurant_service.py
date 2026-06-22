from sqlalchemy.orm import Session

from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate


def list_restaurants(db: Session):
    return db.query(Restaurant).filter(Restaurant.is_active.is_(True)).all()


def get_restaurant_by_slug(db: Session, slug: str):
    return db.query(Restaurant).filter(Restaurant.slug == slug).first()


def create_restaurant(db: Session, restaurant: RestaurantCreate):
    db_restaurant = Restaurant(**restaurant.model_dump())

    db.add(db_restaurant)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant
